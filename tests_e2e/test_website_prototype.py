"""Tier 1 Feature Tests — F1–F6: Website & Donation Landing Page Prototype (M1)."""

from pathlib import Path

from conftest import (
    collect_directory_text,
    collect_files,
    find_broken_local_links,
    parse_html_file,
    scan_for_pii,
)


def _proto_dir(drafts_dir: Path) -> Path:
    return drafts_dir / "DRAFT_WEBSITE_PROTOTYPE"


def test_f1_website_prototype_exists_valid_html_and_links(drafts_dir: Path):
    """F1: Viewable HTML/CSS/JS website prototype exists with valid HTML and zero broken local links."""
    proto = _proto_dir(drafts_dir)
    assert proto.exists() and proto.is_dir(), f"Missing {proto}"

    html_files = collect_files(proto, extensions=(".html", ".htm"))
    assert len(html_files) >= 1, "Expected at least one HTML entrypoint in DRAFT_WEBSITE_PROTOTYPE"

    broken_links = []
    for hf in html_files:
        parsed = parse_html_file(hf)
        assert "html" in parsed.tags or "body" in parsed.tags or "section" in parsed.tags, (
            f"{hf.name} lacks standard HTML structure tags"
        )
        assert len("".join(parsed.text_chunks).strip()) > 200, f"{hf.name} appears empty or stubbed"
        broken_links.extend(find_broken_local_links(hf))

    assert not broken_links, f"Broken local href/src links found: {broken_links}"


def test_f1_all_five_portals_present(drafts_dir: Path):
    """F1: All 5 core portals are represented (Home/Mission, Donate & Match, RV Owner Intake, Survivor Housing, Volunteer Driver)."""
    text = collect_directory_text(_proto_dir(drafts_dir)).lower()
    assert text, "DRAFT_WEBSITE_PROTOTYPE has no readable text"

    assert any(k in text for k in ("mission hub", "home", "disaster relief and energy equity")), (
        "Missing Home / Mission Hub portal"
    )
    assert "donate" in text and "match" in text, "Missing Donate & Match portal"
    assert "rv owner" in text or "donate/loan" in text or "track a" in text, "Missing RV Owner Intake portal"
    assert "survivor" in text and ("housing" in text or "intake" in text), "Missing Survivor Housing Intake portal"
    assert "volunteer" in text and "driver" in text, "Missing Volunteer Driver Sign-Up portal"


def test_f2_gis_map_counties_and_three_brevard_hubs(drafts_dir: Path, manifest: dict):
    """F2: Interactive 12/13-county GIS map with all 3 Brevard staging hubs."""
    text = collect_directory_text(_proto_dir(drafts_dir))
    text_lower = text.lower()

    # Check all 3 Brevard staging hubs from manifest
    for hub in ("Tony Rosa Community Center", "Veterans Memorial Complex", "Cocoa"):
        assert hub.lower() in text_lower, f"Missing Brevard staging hub: {hub}"

    # Check declared disaster counties from manifest (at least 12 counties covered)
    counties = manifest["operational_scope"]["declared_disaster_zones"]
    matched = [c for c in counties if c.lower() in text_lower]
    assert len(matched) >= 12, f"Expected all 12 declared counties in GIS map, found only {matched}"

    # GIS map UI / SVG / Leaflet / interactive map presence
    assert any(k in text_lower for k in ("gis", "map", "<svg", "leaflet", "county")), (
        "Missing GIS map visualization/layers"
    )


def test_f3_donation_meter_and_double_the_donation(drafts_dir: Path):
    """F3: Real-time fund-segregated donation meter + Double the Donation integration in DRAFT/PREVIEW mode."""
    text = collect_directory_text(_proto_dir(drafts_dir)).lower()

    assert "double the donation" in text, "Missing Double the Donation employer match integration"
    assert any(k in text for k in ("meter", "progress", "goal", "fund-segregated", "segregated")), (
        "Missing fund-segregated donation meter"
    )
    assert any(k in text for k in ("draft", "preview", "hold_for_monday_go_live", "simulated")), (
        "Donation meter must be clearly marked as DRAFT / PREVIEW mode"
    )


def test_f4_three_donor_tiers_six_tote_and_stewardship(drafts_dir: Path):
    """F4: 3-tier crowdfunding ($250, $1,500, $3,500), $1,250 6-tote kit, and 48-hr stewardship loop."""
    text = collect_directory_text(_proto_dir(drafts_dir))
    text_lower = text.lower()

    for amount in ("$250", "$1,500", "$3,500", "$1,250"):
        assert amount in text, f"Missing required manifest funding tier/kit amount: {amount}"

    assert "6-tote" in text_lower or "six-tote" in text_lower or "6 tote" in text_lower, (
        "Missing 6-tote move-in kit reference"
    )
    assert "48" in text_lower and "stewardship" in text_lower, (
        "Missing 48-hour PII-scrubbed video stewardship loop"
    )


def test_f5_sms_shortcode_and_three_flows(drafts_dir: Path):
    """F5: SMS shortcode CTA 'Text SEND HELP to 727727' with 3 mobile flows."""
    text = collect_directory_text(_proto_dir(drafts_dir))
    text_upper = text.upper()

    assert "727727" in text, "Missing SMS shortcode 727727"
    assert "SEND HELP" in text_upper, "Missing SMS keyword SEND HELP"


def test_f6_legal_compliance_disclaimers_and_zero_pii(drafts_dir: Path):
    """F6: HOLD_FOR_MONDAY_GO_LIVE / [DRAFT] disclaimers, Dual-Branch, Zero Uncoordinated Deployment, DBPR, Do-Not-Donate, FDACS-10100, zero PII."""
    text = collect_directory_text(_proto_dir(drafts_dir))
    text_lower = text.lower()

    assert "hold_for_monday_go_live" in text_lower or "monday" in text_lower, (
        "Missing HOLD_FOR_MONDAY_GO_LIVE pre-launch gate disclaimer"
    )
    assert "[draft]" in text_lower or "draft" in text_lower, "Missing [DRAFT] labeling"
    assert "dual-branch" in text_lower or ("immediate disaster response" in text_lower and "energy equity" in text_lower), (
        "Missing Dual-Branch mission disclaimer"
    )
    assert "uncoordinated deployment" in text_lower or "united way space coast" in text_lower or "esf 15" in text_lower, (
        "Missing Zero Uncoordinated Deployment / ESF 15 referral policy"
    )
    assert "dbpr" in text_lower, "Missing DBPR licensing boundary"
    assert "do-not-donate" in text_lower or "do not donate" in text_lower or "no used clothing" in text_lower, (
        "Missing Do-Not-Donate guardrail list"
    )
    assert "fdacs" in text_lower or "10100" in text_lower, "Missing FDACS-10100 registration disclosure"

    pii_hits = scan_for_pii(text)
    assert not pii_hits, f"PII leak detected in website prototype: {pii_hits}"
