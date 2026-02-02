"""Regex-based freight term detection with canonicalization and dedup."""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from freight_transcriber.detection.glossary import AMBIGUOUS_TERMS, FREIGHT_GLOSSARY


@dataclass
class DetectedTerm:
    canonical: str
    matched_text: str
    category: str
    context: str  # surrounding sentence/text


@dataclass
class TermDetector:
    """Detects freight/logistics terms in transcribed text."""

    _patterns: dict[str, re.Pattern] = field(default_factory=dict, init=False)
    _seen: set[str] = field(default_factory=set, init=False)
    _recent_terms: list[str] = field(default_factory=list, init=False)

    def __post_init__(self) -> None:
        # Build regex patterns for each canonical term
        for canonical, info in FREIGHT_GLOSSARY.items():
            aliases = info["aliases"]
            # Sort by length descending so longer matches take priority
            sorted_aliases = sorted(aliases, key=len, reverse=True)
            escaped = [re.escape(a) for a in sorted_aliases]
            pattern = r"\b(?:" + "|".join(escaped) + r")\b"
            self._patterns[canonical] = re.compile(pattern, re.IGNORECASE)

    def detect(self, text: str) -> list[DetectedTerm]:
        """Find all freight terms in the given text. Returns only newly-seen terms."""
        found: list[DetectedTerm] = []
        found_canonicals: set[str] = set()

        for canonical, pattern in self._patterns.items():
            match = pattern.search(text)
            if match:
                found_canonicals.add(canonical)

        # Filter ambiguous terms: only include if at least one non-ambiguous term is also present
        non_ambiguous = found_canonicals - AMBIGUOUS_TERMS
        if not non_ambiguous:
            # No non-ambiguous terms found — only keep non-ambiguous matches
            found_canonicals = found_canonicals - AMBIGUOUS_TERMS

        for canonical in found_canonicals:
            if canonical in self._seen:
                continue
            pattern = self._patterns[canonical]
            match = pattern.search(text)
            if match:
                self._seen.add(canonical)
                self._recent_terms.append(canonical)
                found.append(
                    DetectedTerm(
                        canonical=canonical,
                        matched_text=match.group(),
                        category=FREIGHT_GLOSSARY[canonical]["category"],
                        context=text,
                    )
                )

        return found

    def reset(self) -> None:
        """Clear seen terms (e.g., for a new call)."""
        self._seen.clear()
        self._recent_terms.clear()

    @property
    def seen_count(self) -> int:
        return len(self._seen)
