"""Tests for chunker utility functions (no audio hardware needed)."""

import numpy as np

from freight_transcriber.transcription.chunker import (
    deduplicate_overlap,
    resample,
    rms_db,
)


def test_rms_db_silence():
    silence = np.zeros(1000, dtype=np.float32)
    assert rms_db(silence) == -100.0


def test_rms_db_unity():
    # A constant signal of 1.0 should have RMS of 0 dB
    unity = np.ones(1000, dtype=np.float32)
    assert abs(rms_db(unity) - 0.0) < 0.01


def test_rms_db_half():
    # RMS of 0.5 should be ~-6 dB
    half = np.full(1000, 0.5, dtype=np.float32)
    db = rms_db(half)
    assert -6.5 < db < -5.5


def test_resample_same_rate():
    audio = np.random.randn(1000).astype(np.float32)
    result = resample(audio, 16000, 16000)
    np.testing.assert_array_equal(audio, result)


def test_resample_downsample():
    # 48kHz -> 16kHz should produce 1/3 samples
    audio = np.random.randn(48000).astype(np.float32)
    result = resample(audio, 48000, 16000)
    assert len(result) == 16000


def test_resample_upsample():
    audio = np.random.randn(16000).astype(np.float32)
    result = resample(audio, 16000, 48000)
    assert len(result) == 48000


def test_deduplicate_overlap_removes_matching_tail():
    prev = "the quick brown fox jumps over"
    curr = "fox jumps over the lazy dog"
    result = deduplicate_overlap(prev, curr, n_words=3)
    assert result == "the lazy dog"


def test_deduplicate_overlap_no_match():
    prev = "hello world this is a test"
    curr = "something completely different here now"
    result = deduplicate_overlap(prev, curr, n_words=3)
    assert result == curr


def test_deduplicate_overlap_empty_prev():
    result = deduplicate_overlap("", "hello world", n_words=3)
    assert result == "hello world"


def test_deduplicate_overlap_empty_curr():
    result = deduplicate_overlap("hello world", "", n_words=3)
    assert result == ""


def test_deduplicate_overlap_short_text():
    # Less than n_words, should return curr unchanged
    result = deduplicate_overlap("hi", "there", n_words=5)
    assert result == "there"
