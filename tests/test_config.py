"""Tests for configuration defaults."""

from freight_transcriber.config import Settings


def test_default_settings():
    s = Settings()
    assert s.chunk_duration == 3.0
    assert s.overlap_duration == 1.0
    assert s.silence_threshold_db == -40.0
    assert s.target_sample_rate == 16000
    assert s.sample_rate == 48000
    assert s.max_concurrent_explanations == 3


def test_whisper_model_default():
    s = Settings()
    assert "whisper" in s.whisper_model.lower()


def test_claude_model_default():
    s = Settings()
    assert "claude" in s.claude_model
