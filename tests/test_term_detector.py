"""Tests for the term detector."""

from freight_transcriber.detection.term_detector import TermDetector


def test_detects_bol():
    d = TermDetector()
    terms = d.detect("We need to check the BOL before the pickup")
    canonicals = {t.canonical for t in terms}
    assert "BOL" in canonicals


def test_detects_full_phrase():
    d = TermDetector()
    terms = d.detect("The bill of lading is missing some details")
    canonicals = {t.canonical for t in terms}
    assert "BOL" in canonicals


def test_detects_multiple_terms():
    d = TermDetector()
    terms = d.detect(
        "We need to check the BOL before the drayage pickup for the LTL shipment"
    )
    canonicals = {t.canonical for t in terms}
    assert "BOL" in canonicals
    assert "DRAYAGE" in canonicals
    assert "LTL" in canonicals


def test_dedup_same_session():
    d = TermDetector()
    terms1 = d.detect("Check the BOL for the drayage")
    terms2 = d.detect("Another BOL is needed for the drayage")
    # Second call should return no new terms since BOL and DRAYAGE were already seen
    assert len(terms2) == 0
    assert d.seen_count >= 2


def test_reset_clears_seen():
    d = TermDetector()
    d.detect("Check the BOL")
    assert d.seen_count > 0
    d.reset()
    assert d.seen_count == 0
    terms = d.detect("Check the BOL again")
    assert len(terms) > 0


def test_ambiguous_terms_filtered_when_alone():
    d = TermDetector()
    # "warehouse" alone is ambiguous
    terms = d.detect("We have a big warehouse over there")
    canonicals = {t.canonical for t in terms}
    assert "WAREHOUSE" not in canonicals


def test_ambiguous_terms_pass_with_freight_context():
    d = TermDetector()
    # "warehouse" alongside "BOL" (non-ambiguous) should be detected
    terms = d.detect("Check the BOL and send it to the warehouse")
    canonicals = {t.canonical for t in terms}
    assert "BOL" in canonicals
    assert "WAREHOUSE" in canonicals


def test_case_insensitive():
    d = TermDetector()
    terms = d.detect("the reefer unit is cold for the ltl shipment")
    canonicals = {t.canonical for t in terms}
    assert "REEFER" in canonicals
    assert "LTL" in canonicals


def test_matched_text_preserved():
    d = TermDetector()
    terms = d.detect("Check the bill of lading")
    bol_term = [t for t in terms if t.canonical == "BOL"][0]
    assert bol_term.matched_text.lower() == "bill of lading"


def test_context_is_full_text():
    d = TermDetector()
    text = "We need drayage for the LTL container pickup"
    terms = d.detect(text)
    for t in terms:
        assert t.context == text


def test_category_populated():
    d = TermDetector()
    terms = d.detect("The reefer is at 34F for the FTL")
    for t in terms:
        assert t.category, f"Term {t.canonical} has no category"
