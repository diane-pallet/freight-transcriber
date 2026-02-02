"""Application configuration via environment variables and .env file."""

from __future__ import annotations

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    model_config = {"env_prefix": "FT_", "env_file": ".env", "extra": "ignore"}

    # Audio
    audio_device: str | None = None  # None = auto-detect BlackHole
    sample_rate: int = 48000  # Capture at device native rate
    target_sample_rate: int = 16000  # Whisper expects 16kHz
    channels: int = 2

    # Chunking
    chunk_duration: float = 3.0  # seconds per chunk
    overlap_duration: float = 1.0  # seconds of overlap between chunks
    silence_threshold_db: float = -40.0  # RMS below this = silence

    # Whisper
    whisper_model: str = "mlx-community/whisper-small-mlx"
    whisper_language: str = "en"

    # Claude
    anthropic_api_key: str = ""
    claude_model: str = "claude-sonnet-4-5-20250929"
    max_concurrent_explanations: int = 3
    max_explanation_tokens: int = 200

    # UI
    max_transcript_lines: int = 500
    log_transcript: bool = False
    transcript_log_path: str = "transcript.log"


settings = Settings()
