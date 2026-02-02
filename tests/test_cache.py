"""Tests for the explanation cache."""

from freight_transcriber.explainer.cache import ExplanationCache


def test_empty_cache():
    c = ExplanationCache()
    assert c.count == 0
    assert not c.is_explained("BOL")
    assert c.get("BOL") is None


def test_store_and_retrieve():
    c = ExplanationCache()
    c.store("BOL", "Bill of Lading explanation")
    assert c.is_explained("BOL")
    assert c.get("BOL") == "Bill of Lading explanation"
    assert c.count == 1


def test_reset():
    c = ExplanationCache()
    c.store("BOL", "explanation")
    c.store("LTL", "explanation")
    assert c.count == 2
    c.reset()
    assert c.count == 0
    assert not c.is_explained("BOL")
