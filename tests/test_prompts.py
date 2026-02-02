"""Tests for prompt templates."""

from freight_transcriber.explainer.prompts import SYSTEM_PROMPT, build_user_prompt


def test_system_prompt_nonempty():
    assert len(SYSTEM_PROMPT) > 50


def test_system_prompt_mentions_freight():
    assert "freight" in SYSTEM_PROMPT.lower()


def test_build_user_prompt_includes_term():
    prompt = build_user_prompt("BOL", "bill of lading", "Check the bill of lading")
    assert "BOL" in prompt
    assert "bill of lading" in prompt
    assert "Check the bill of lading" in prompt


def test_build_user_prompt_includes_context():
    ctx = "We need to verify the BOL before the truck arrives"
    prompt = build_user_prompt("BOL", "BOL", ctx)
    assert ctx in prompt
