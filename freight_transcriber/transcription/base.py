"""Transcriber backend protocol."""

from __future__ import annotations

from typing import Protocol

import numpy as np


class TranscriberBackend(Protocol):
    """Protocol for swappable Whisper backends."""

    def load_model(self) -> None:
        """Pre-load the model weights."""
        ...

    def transcribe(self, audio: np.ndarray, sample_rate: int = 16000) -> str:
        """Transcribe a float32 audio array and return the text."""
        ...
