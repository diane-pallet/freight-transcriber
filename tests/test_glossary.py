"""Tests for the freight glossary."""

from freight_transcriber.detection.glossary import AMBIGUOUS_TERMS, FREIGHT_GLOSSARY


def test_glossary_has_terms():
    assert len(FREIGHT_GLOSSARY) > 50


def test_every_term_has_aliases_and_category():
    for canonical, info in FREIGHT_GLOSSARY.items():
        assert "aliases" in info, f"{canonical} missing aliases"
        assert "category" in info, f"{canonical} missing category"
        assert len(info["aliases"]) > 0, f"{canonical} has no aliases"


def test_all_aliases_lowercase():
    for canonical, info in FREIGHT_GLOSSARY.items():
        for alias in info["aliases"]:
            assert alias == alias.lower(), (
                f"{canonical}: alias '{alias}' should be lowercase"
            )


def test_ambiguous_terms_subset_of_glossary():
    for term in AMBIGUOUS_TERMS:
        assert term in FREIGHT_GLOSSARY, f"Ambiguous term '{term}' not in glossary"


def test_no_duplicate_aliases_across_terms():
    seen = {}
    for canonical, info in FREIGHT_GLOSSARY.items():
        for alias in info["aliases"]:
            if alias in seen:
                # Some short aliases like acronyms could legitimately overlap,
                # but full phrases should not
                if len(alias) > 3:
                    assert False, (
                        f"Alias '{alias}' used by both '{seen[alias]}' and '{canonical}'"
                    )
            seen[alias] = canonical
