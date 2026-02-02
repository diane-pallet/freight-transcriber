"""Session deduplication cache for explanations."""

from __future__ import annotations


class ExplanationCache:
    """Tracks which terms have already been explained this session."""

    def __init__(self) -> None:
        self._explained: dict[str, str] = {}  # canonical -> explanation

    def is_explained(self, canonical: str) -> bool:
        return canonical in self._explained

    def store(self, canonical: str, explanation: str) -> None:
        self._explained[canonical] = explanation

    def get(self, canonical: str) -> str | None:
        return self._explained.get(canonical)

    def reset(self) -> None:
        self._explained.clear()

    @property
    def count(self) -> int:
        return len(self._explained)
