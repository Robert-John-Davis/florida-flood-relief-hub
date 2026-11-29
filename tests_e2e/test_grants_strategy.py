"""Tier 1 Feature Tests — F12–F15: Grants Research, Strategy & LOI Drafts (M3)."""

from pathlib import Path

from conftest import collect_directory_text, scan_for_pii


def _grants_dir(drafts_dir: Path) -> Path:
    return drafts_dir / "DRAFT_GRANTS_STRATEGY"


def test_f12_florida_disaster_fund_strategy(drafts_dir: Path):
    """F12: Florida Disaster Fund via Volunteer Florida Foundation, VOAD/MOU & Long-Term Recovery tracks."""
    gdir = _grants_dir(drafts_dir)
    assert gdir.exists() and gdir.is_dir(), f"Missing {gdir}"

    text = collect_directory_text(gdir).lower()
    assert "florida disaster fund" in text, "Missing Florida Disaster Fund strategy"
    assert "volunteer florida" in text, "Missing Volunteer Florida Foundation reference"
    assert "voad" in text or "mou" in text, "Missing VOAD / MOU track"
    assert "long-term recovery" in text or "long term recovery" in text, "Missing Long-Term Recovery track"


def test_f13_fema_pa_category_b_and_cdbg_dr(drafts_dir: Path):
    """F13: FEMA PA Category B (44 CFR 206 / 2 CFR 200, PNP facility/pass-through) & CDBG-DR."""
    text = collect_directory_text(_grants_dir(drafts_dir)).lower()

    assert "fema" in text and "category b" in text, "Missing FEMA PA Category B strategy"
    assert "44 cfr" in text and "206" in text, "Missing 44 CFR Part 206 citation"
    assert "2 cfr 200" in text or "2 cfr part 200" in text, "Missing 2 CFR 200 procurement/audit readiness"
    assert "pnp" in text or "private nonprofit" in text or "pass-through" in text, (
        "Missing PNP facility / local government pass-through distinction"
    )
    assert "cdbg-dr" in text or "cdbg dr" in text, "Missing CDBG-DR strategy"


def test_f14_hhs_liheap_and_doe_wap_strategy(drafts_dir: Path):
    """F14: HHS LIHEAP & DOE WAP (10 CFR 440, FloridaCommerce / CAAs, DBPR Class A/B)."""
    text = collect_directory_text(_grants_dir(drafts_dir)).lower()

    assert "liheap" in text, "Missing HHS LIHEAP strategy"
    assert "wap" in text or "weatherization assistance program" in text, "Missing DOE WAP strategy"
    assert "10 cfr" in text and "440" in text, "Missing 10 CFR Part 440 citation"
    assert "floridacommerce" in text or "community action" in text or "caa" in text, (
        "Missing FloridaCommerce / Community Action Agencies (CAAs) subrecipient path"
    )
    assert "dbpr" in text and ("class a" in text or "class b" in text), (
        "Missing DBPR Class A/B HVAC contractor licensing boundary"
    )


def test_f15_corporate_foundations_and_draft_lois(drafts_dir: Path):
    """F15: Corporate Foundations Matrix & LOI drafts (Generac, Home Depot/Lowe's, Marriott/Hilton $166/night, AAON), [DRAFT] labeled."""
    text = collect_directory_text(_grants_dir(drafts_dir))
    text_lower = text.lower()

    for partner in ("generac", "home depot", "lowe", "marriott", "hilton", "aaon"):
        assert partner in text_lower, f"Missing corporate foundation/partner: {partner}"

    assert "$166" in text or "166/night" in text_lower or "166.0" in text, (
        "Missing $166/night GSA FY2026 Brevard lodging cap"
    )
    assert "[draft]" in text_lower, "Grant LOIs and strategy docs must be clearly labeled [DRAFT]"

    pii_hits = scan_for_pii(text)
    assert not pii_hits, f"PII leak detected in grants strategy: {pii_hits}"
