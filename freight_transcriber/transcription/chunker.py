"""Audio chunker with overlap and silence gating."""

from __future__ import annotations

import asyncio
import logging
from collections import deque

import numpy as np

from freight_transcriber.config import settings
from freight_transcriber.transcription.base import TranscriberBackend

log = logging.getLogger(__name__)


def rms_db(audio: np.ndarray) -> float:
    """Compute RMS level in dB."""
    rms = np.sqrt(np.mean(audio**2))
    if rms < 1e-10:
        return -100.0
    return 20 * np.log10(rms)


def resample(audio: np.ndarray, src_rate: int, dst_rate: int) -> np.ndarray:
    """Simple linear-interpolation resample."""
    if src_rate == dst_rate:
        return audio
    ratio = dst_rate / src_rate
    new_len = int(len(audio) * ratio)
    indices = np.linspace(0, len(audio) - 1, new_len)
    return np.interp(indices, np.arange(len(audio)), audio).astype(np.float32)


def deduplicate_overlap(prev_text: str, curr_text: str, n_words: int = 5) -> str:
    """Remove overlapping words between consecutive transcriptions."""
    if not prev_text or not curr_text:
        return curr_text
    prev_words = prev_text.split()
    curr_words = curr_text.split()
    if len(prev_words) < n_words or len(curr_words) < n_words:
        return curr_text
    # Check if the end of prev matches the start of curr
    prev_tail = prev_words[-n_words:]
    for i in range(min(n_words, len(curr_words))):
        if curr_words[: i + 1] == prev_tail[-(i + 1) :]:
            return " ".join(curr_words[i + 1 :])
    return curr_text


class AudioChunker:
    """Accumulates audio blocks into overlapping chunks, gates silence, runs Whisper."""

    def __init__(
        self,
        backend: TranscriberBackend,
        audio_queue: asyncio.Queue[np.ndarray | None],
        text_queue: asyncio.Queue[str | None],
        native_sample_rate: int | None = None,
    ) -> None:
        self.backend = backend
        self.audio_queue = audio_queue
        self.text_queue = text_queue
        self.native_sr = native_sample_rate or settings.sample_rate
        self._lock = asyncio.Lock()
        self._prev_text = ""
        self._buffer: deque[np.ndarray] = deque()
        self._buffer_samples = 0
        self._chunk_samples = int(self.native_sr * settings.chunk_duration)
        self._overlap_samples = int(self.native_sr * settings.overlap_duration)
        self._running = False

    async def run(self) -> None:
        """Main loop: accumulate audio blocks, form chunks, transcribe."""
        self._running = True
        while self._running:
            block = await self.audio_queue.get()
            if block is None:
                break

            self._buffer.append(block)
            self._buffer_samples += len(block)

            if self._buffer_samples >= self._chunk_samples:
                # Concatenate buffer into a chunk
                chunk = np.concatenate(list(self._buffer))
                # Keep overlap for next chunk
                overlap_start = max(0, len(chunk) - self._overlap_samples)
                overlap = chunk[overlap_start:]
                self._buffer.clear()
                self._buffer.append(overlap)
                self._buffer_samples = len(overlap)

                # Silence gate
                level = rms_db(chunk)
                if level < settings.silence_threshold_db:
                    log.debug("Silence detected (%.1f dB), skipping chunk", level)
                    continue

                # Downsample
                audio_16k = resample(chunk, self.native_sr, settings.target_sample_rate)

                # Transcribe (offload to thread, serialized)
                async with self._lock:
                    text = await asyncio.to_thread(
                        self.backend.transcribe, audio_16k, settings.target_sample_rate
                    )

                if not text:
                    continue

                # Deduplicate overlap
                text = deduplicate_overlap(self._prev_text, text)
                self._prev_text = text

                if text.strip():
                    await self.text_queue.put(text.strip())

        # Signal downstream
        await self.text_queue.put(None)

    def stop(self) -> None:
        self._running = False
