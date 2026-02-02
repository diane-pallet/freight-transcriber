"""Claude-powered freight term explainer with async concurrency control."""

from __future__ import annotations

import asyncio
import logging

from anthropic import AsyncAnthropic

from freight_transcriber.config import settings
from freight_transcriber.detection.term_detector import DetectedTerm
from freight_transcriber.explainer.cache import ExplanationCache
from freight_transcriber.explainer.prompts import SYSTEM_PROMPT, build_user_prompt

log = logging.getLogger(__name__)


class ClaudeExplainer:
    """Explains freight terms using Claude API with concurrency limiting."""

    def __init__(self) -> None:
        self._client = AsyncAnthropic(api_key=settings.anthropic_api_key)
        self._semaphore = asyncio.Semaphore(settings.max_concurrent_explanations)
        self.cache = ExplanationCache()

    async def explain(self, term: DetectedTerm) -> tuple[str, str] | None:
        """Explain a detected term. Returns (canonical, explanation) or None if cached/failed."""
        if self.cache.is_explained(term.canonical):
            return None

        async with self._semaphore:
            try:
                response = await self._client.messages.create(
                    model=settings.claude_model,
                    max_tokens=settings.max_explanation_tokens,
                    system=SYSTEM_PROMPT,
                    messages=[
                        {
                            "role": "user",
                            "content": build_user_prompt(
                                term.canonical, term.matched_text, term.context
                            ),
                        }
                    ],
                )
                explanation = response.content[0].text.strip()
                self.cache.store(term.canonical, explanation)
                return (term.canonical, explanation)
            except Exception:
                log.exception("Failed to explain term: %s", term.canonical)
                return None

    async def explain_batch(
        self, terms: list[DetectedTerm]
    ) -> list[tuple[str, str]]:
        """Explain multiple terms concurrently. Returns list of (canonical, explanation)."""
        tasks = [self.explain(t) for t in terms]
        results = await asyncio.gather(*tasks)
        return [r for r in results if r is not None]

    def reset(self) -> None:
        self.cache.reset()
