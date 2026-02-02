"""Wires async pipeline stages together: capture → chunker → detector → explainer → UI."""

from __future__ import annotations

import asyncio
import logging
from datetime import datetime

import numpy as np
import sounddevice as sd

from freight_transcriber.audio.capture import AudioCapture
from freight_transcriber.audio.devices import get_device_index
from freight_transcriber.config import settings
from freight_transcriber.detection.term_detector import DetectedTerm, TermDetector
from freight_transcriber.explainer.claude_explainer import ClaudeExplainer
from freight_transcriber.transcription.chunker import AudioChunker
from freight_transcriber.transcription.mlx_backend import MLXWhisperBackend

log = logging.getLogger(__name__)


class Pipeline:
    """Manages the async pipeline from audio capture through to UI updates."""

    def __init__(self, app) -> None:  # app: FreightTranscriberApp
        self.app = app
        self._tasks: list[asyncio.Task] = []

        # Queues
        self.audio_queue: asyncio.Queue[np.ndarray | None] = asyncio.Queue(maxsize=200)
        self.text_queue: asyncio.Queue[str | None] = asyncio.Queue(maxsize=50)

        # Components (initialized in start())
        self.capture = AudioCapture(self.audio_queue)
        self.backend = MLXWhisperBackend()
        self.detector = TermDetector()
        self.explainer = ClaudeExplainer()
        self.chunker: AudioChunker | None = None
        self._native_sr: int = settings.sample_rate

        # Transcript log file handle
        self._log_file = None

    async def start(self) -> None:
        """Start all pipeline stages."""
        # Resolve native sample rate
        device_idx = get_device_index(settings.audio_device)
        dev_info = sd.query_devices(device_idx)
        native_sr = int(dev_info["default_samplerate"])
        self._native_sr = native_sr if native_sr > 0 else settings.sample_rate

        self.chunker = AudioChunker(
            backend=self.backend,
            audio_queue=self.audio_queue,
            text_queue=self.text_queue,
            native_sample_rate=self._native_sr,
        )

        # Pre-warm Whisper model in a thread
        log.info("Pre-warming Whisper model...")
        await asyncio.to_thread(self.backend.load_model)
        log.info("Whisper model ready.")

        # Open transcript log if enabled
        if settings.log_transcript:
            self._log_file = open(settings.transcript_log_path, "a")

        # Start audio capture
        await self.capture.start()

        # Launch async workers
        self._tasks.append(asyncio.create_task(self.chunker.run(), name="chunker"))
        self._tasks.append(asyncio.create_task(self._detection_loop(), name="detector"))

    async def _detection_loop(self) -> None:
        """Read transcribed text, detect terms, request explanations, push to UI."""
        chunk_count = 0
        while True:
            text = await self.text_queue.get()
            if text is None:
                break

            chunk_count += 1
            timestamp = datetime.now().strftime("%H:%M:%S")

            # Log transcript
            if self._log_file:
                self._log_file.write(f"[{timestamp}] {text}\n")
                self._log_file.flush()

            # Push transcript to UI
            self.app.call_from_thread_safe(
                self.app.on_transcript_line, timestamp, text, chunk_count
            )

            # Detect freight terms
            terms = self.detector.detect(text)
            if terms:
                # Explain asynchronously (don't block detection)
                asyncio.create_task(self._explain_terms(terms))

    async def _explain_terms(self, terms: list[DetectedTerm]) -> None:
        """Get Claude explanations for detected terms and push to UI."""
        results = await self.explainer.explain_batch(terms)
        for canonical, explanation in results:
            self.app.call_from_thread_safe(
                self.app.on_explanation, canonical, explanation
            )

    async def stop(self) -> None:
        """Gracefully shut down all pipeline stages."""
        self.chunker.stop()
        await self.capture.stop()

        for task in self._tasks:
            task.cancel()
            try:
                await task
            except asyncio.CancelledError:
                pass
        self._tasks.clear()

        if self._log_file:
            self._log_file.close()
            self._log_file = None

    def pause(self) -> None:
        self.capture.pause()

    def resume(self) -> None:
        self.capture.resume()

    @property
    def paused(self) -> bool:
        return self.capture.paused
