"""mlx-whisper transcription backend for Apple Silicon GPU acceleration."""

from __future__ import annotations

import logging

import numpy as np

from freight_transcriber.config import settings

log = logging.getLogger(__name__)


class MLXWhisperBackend:
    """Whisper backend using mlx-whisper for Metal GPU acceleration."""

    def __init__(self, model_name: str | None = None) -> None:
        self.model_name = model_name or settings.whisper_model
        self._loaded = False

    def load_model(self) -> None:
        """Pre-load the model to avoid cold-start latency."""
        import mlx_whisper

        log.info("Pre-warming mlx-whisper model: %s", self.model_name)
        # Transcribe a short silent buffer to trigger model loading
        silence = np.zeros(16000, dtype=np.float32)
        mlx_whisper.transcribe(
            silence,
            path_or_hf_repo=self.model_name,
            language=settings.whisper_language,
        )
        self._loaded = True
        log.info("Model loaded.")

    def transcribe(self, audio: np.ndarray, sample_rate: int = 16000) -> str:
        """Transcribe float32 audio. Audio must be 16kHz mono."""
        import mlx_whisper

        result = mlx_whisper.transcribe(
            audio,
            path_or_hf_repo=self.model_name,
            language=settings.whisper_language,
            fp16=False,
        )
        return result.get("text", "").strip()
