"""Audio capture from BlackHole via sounddevice, pushes chunks to an asyncio queue."""

from __future__ import annotations

import asyncio
import logging

import numpy as np
import sounddevice as sd

from freight_transcriber.audio.devices import get_device_index
from freight_transcriber.config import settings

log = logging.getLogger(__name__)


class AudioCapture:
    """Captures audio from a virtual audio device and pushes raw float32 chunks to a queue."""

    def __init__(self, audio_queue: asyncio.Queue[np.ndarray | None]) -> None:
        self.audio_queue = audio_queue
        self._stream: sd.InputStream | None = None
        self._device_index: int | None = None
        self._paused = False

    async def start(self) -> None:
        self._device_index = get_device_index(settings.audio_device)
        dev_info = sd.query_devices(self._device_index)
        native_sr = int(dev_info["default_samplerate"])
        actual_sr = native_sr if native_sr > 0 else settings.sample_rate
        channels = min(settings.channels, int(dev_info["max_input_channels"]))

        log.info(
            "Opening audio stream: device=%s sr=%d ch=%d",
            dev_info["name"],
            actual_sr,
            channels,
        )

        loop = asyncio.get_running_loop()
        blocksize = int(actual_sr * 0.1)  # 100ms blocks

        def callback(indata: np.ndarray, frames: int, time_info, status) -> None:
            if status:
                log.warning("Audio status: %s", status)
            if self._paused:
                return
            # Convert to mono float32
            data = indata.copy()
            if data.ndim > 1:
                data = data.mean(axis=1)
            try:
                loop.call_soon_threadsafe(self._enqueue, data)
            except RuntimeError:
                pass  # loop closed

        self._stream = sd.InputStream(
            device=self._device_index,
            samplerate=actual_sr,
            channels=channels,
            dtype="float32",
            blocksize=blocksize,
            callback=callback,
        )
        self._stream.start()

    def _enqueue(self, data: np.ndarray) -> None:
        try:
            self.audio_queue.put_nowait(data)
        except asyncio.QueueFull:
            # Drop oldest to prevent backpressure
            try:
                self.audio_queue.get_nowait()
            except asyncio.QueueEmpty:
                pass
            try:
                self.audio_queue.put_nowait(data)
            except asyncio.QueueFull:
                pass

    def pause(self) -> None:
        self._paused = True

    def resume(self) -> None:
        self._paused = False

    @property
    def paused(self) -> bool:
        return self._paused

    async def stop(self) -> None:
        if self._stream is not None:
            self._stream.stop()
            self._stream.close()
            self._stream = None
        # Signal downstream
        await self.audio_queue.put(None)
