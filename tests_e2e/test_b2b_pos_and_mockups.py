"""Tier 1 Feature Tests — F16–F19: B2B Outreach, 7-POS Round-Up Matrix, FL CCV & Promo Mockups (M4)."""

from pathlib import Path

from conftest import (
    collect_directory_text,
    collect_files,
    find_broken_local_links,
    parse_html_file,
    scan_for_pii,
)


def _b2b_dir(drafts_dir: Path) -> Path:
    return drafts_dir / "DRAFT_B2B_POS_AND_PROMO_MOCKUPS"


def test_f16_b2b_outreach_packets_and_partners(drafts_dir: Path):
    """F16: B2B outreach pitch packets & scripts for all target partners."""
    bdir = _b2b_dir(drafts_dir)
    assert bdir.exists() and bdir.is_dir(), f"Missing {bdir}"

    text = collect_directory_text(bdir)
    text_lower = text.lower()

    for partner in ("cooper & hunter", "generac", "aaon", "whynter", "pilot", "wex", "marriott", "hilton"):
        assert partner in text_lower, f"Missing B2B outreach target: {partner}"

    pii_hits = scan_for_pii(text)
    assert not pii_hits, f"PII leak detected in B2B/POS drafts: {pii_hits}"


def test_f17_seven_pos_systems_accurate_roundup_matrix(drafts_dir: Path):
    """F17: All 7 POS systems accurately documented with factual round-up/match caveats."""
    text = collect_directory_text(_b2b_dir(drafts_dir)).lower()

    # 1. Square: explicitly states NO native round-up
    assert "square" in text, "Missing Square POS documentation"
    assert any(
        phrase in text
        for phrase in ("no native round-up", "no native roundup", "does not have native round-up", "lacks native round-up", "not natively support round-up")
    ), "Square POS documentation must explicitly state NO native round-up support"

    # 2. Clover: App Market / Donate at Checkout
    assert "clover" in text, "Missing Clover POS documentation"
    assert "app market" in text or "donate at checkout" in text, (
        "Clover POS documentation must reference App Market / Donate at Checkout"
    )

    # 3. Toast: AOGF / toast.org
    assert "toast" in text, "Missing Toast POS documentation"
    assert "aogf" in text or "toast.org" in text, (
        "Toast POS documentation must reference AOGF / toast.org"
    )

    # 4-7. Shopify POS, Stripe Terminal, Lightspeed, NCR / Aloha
    assert "shopify" in text, "Missing Shopify POS documentation"
    assert "stripe terminal" in text or ("stripe" in text and "terminal" in text), (
        "Missing Stripe Terminal documentation"
    )
    assert "lightspeed" in text, "Missing Lightspeed POS documentation"
    assert "ncr" in text or "aloha" in text, "Missing NCR / Aloha POS documentation"


def test_f18_florida_ccv_legal_compliance(drafts_dir: Path):
    """F18: Florida CCV compliance (Fla. Stat. § 496.414, FDACS-10100, written consent, 3-year accounting)."""
    text = collect_directory_text(_b2b_dir(drafts_dir)).lower()

    assert "496.414" in text, "Missing Fla. Stat. § 496.414 citation"
    assert "fdacs" in text or "10100" in text, "Missing FDACS-10100 registration reference"
    assert "written consent" in text or "written agreement" in text, (
        "Missing written CCV consent requirement"
    )
    assert "3-year" in text or "3 year" in text or "three year" in text or "three-year" in text, (
        "Missing 3-year accounting retention requirement"
    )


def test_f19_four_viewable_html_promo_mockups(drafts_dir: Path):
    """F19: 4 viewable HTML promo mockups (Sponsor Card, Social Shoutout, QR Flyer, Receipt Badge), valid HTML, [DRAFT]/MOCKUP labeled."""
    bdir = _b2b_dir(drafts_dir)
    html_files = collect_files(bdir, extensions=(".html", ".htm"))
    assert len(html_files) >= 4, (
        f"Expected at least 4 viewable HTML promo mockups in {bdir}, found {len(html_files)}: {[f.name for f in html_files]}"
    )

    broken_links = []
    combined_html_text = ""
    for hf in html_files:
        parsed = parse_html_file(hf)
        assert "html" in parsed.tags or "body" in parsed.tags or "div" in parsed.tags, (
            f"{hf.name} lacks valid HTML structure"
        )
        raw = hf.read_text(encoding="utf-8")
        raw_lower = raw.lower()
        assert "[draft]" in raw_lower or "mockup" in raw_lower or "draft" in raw_lower, (
            f"Promo mockup {hf.name} must be clearly labeled [DRAFT] or MOCKUP"
        )
        broken_links.extend(find_broken_local_links(hf))
        combined_html_text += "\n" + raw_lower

    assert not broken_links, f"Broken local links in promo mockups: {broken_links}"

    # Verify all 4 mockup types are covered
    assert "sponsor" in combined_html_text, "Missing Website Sponsor Card mockup"
    assert "social" in combined_html_text or "shoutout" in combined_html_text, "Missing Social Shoutout mockup"
    assert "qr" in combined_html_text or "flyer" in combined_html_text, "Missing Printable Counter/Window QR Flyer mockup"
    assert "receipt" in combined_html_text or "badge" in combined_html_text, "Missing Digital/Receipt Badge mockup"
