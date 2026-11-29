"""Tier 1 Feature Tests — F7–F11: Social Media, Outreach & All-Squad Day-1 Pack (M2)."""

from pathlib import Path

from conftest import collect_directory_text, find_17_point_typos, scan_for_pii


def _social_dir(drafts_dir: Path) -> Path:
    return drafts_dir / "DRAFT_SOCIAL_AND_OUTREACH"


def test_f7_video_scripts_and_pii_clearance(drafts_dir: Path):
    """F7: 30s/60s short-form video scripts & storyboards (0:00–0:60) with PII clearance gates."""
    social = _social_dir(drafts_dir)
    assert social.exists() and social.is_dir(), f"Missing {social}"

    text = collect_directory_text(social)
    text_lower = text.lower()

    assert "0:00" in text, "Missing video storyboard timestamp 0:00"
    assert any(ts in text for ts in ("0:30", "0:60", "1:00", "0:45")), (
        "Missing 30s/60s video script duration timestamps"
    )
    assert "compliance_pii_cleared" in text_lower or ("pii" in text_lower and "clear" in text_lower), (
        "Missing compliance_pii_cleared / PII clearance gate"
    )

    pii_hits = scan_for_pii(text)
    assert not pii_hits, f"PII leak detected in social/outreach drafts: {pii_hits}"


def test_f8_fifteen_point_inspection_consistency_no_17_pt_typo(drafts_dir: Path):
    """F8: Winter Storage Hack alignment — 15-point inspection everywhere, ZERO 17-point/17-pt typos in 99_DRAFTS_SAMPLES_MOCKUPS/."""
    typos = find_17_point_typos(drafts_dir)
    assert not typos, f"Found '17-point'/'17-pt' typo in 99_DRAFTS_SAMPLES_MOCKUPS/: {typos}"

    text = collect_directory_text(drafts_dir).lower()
    assert "15-point" in text or "15 point" in text or "15-pt" in text, (
        "Expected 15-point inspection reference in 99_DRAFTS_SAMPLES_MOCKUPS/"
    )


def test_f9_daily_three_slot_cadence_and_cross_squad_hooks(drafts_dir: Path):
    """F9: Daily 3-slot cadence (Morning/Midday/Evening) + cross-squad hooks (01, 10, 11, 13)."""
    text = collect_directory_text(_social_dir(drafts_dir)).lower()

    for slot in ("morning", "midday", "evening"):
        assert slot in text, f"Missing daily cadence slot: {slot}"

    for sq in ("01", "10", "11", "13"):
        assert any(
            pat in text
            for pat in (f"squad_{sq}", f"squad {sq}", f"squad {int(sq)}")
        ), f"Missing cross-squad hook for Squad {sq}"


def test_f10_creative_outreach_idea_bank(drafts_dir: Path):
    """F10: Creative Outreach Idea Bank covering community, RV owner, faith/civic, and local partner ideas."""
    text = collect_directory_text(_social_dir(drafts_dir)).lower()

    assert "outreach" in text and "idea" in text, "Missing Creative Outreach Idea Bank"
    assert any(k in text for k in ("rv owner", "dealership", "campground", "storage")), (
        "Missing RV owner outreach ideas"
    )
    assert any(k in text for k in ("faith", "church", "civic", "rotary", "vfw", "hoa")), (
        "Missing faith/civic outreach ideas"
    )


def test_f11_all_squad_day1_readiness_and_readme_index(drafts_dir: Path, operations_dir: Path):
    """F11: All-squad Day-1 readiness (01, 06, 07, 09, 10, 11, 12), DAY_1_STEP_BY_STEP_ACTION_PLAN alignment, and README index."""
    text = collect_directory_text(_social_dir(drafts_dir)).lower()

    for sq in ("01", "06", "07", "09", "10", "11", "12"):
        assert any(
            pat in text
            for pat in (f"squad_{sq}", f"squad {sq}", f"squad {int(sq)}")
        ), f"Missing Day-1 readiness deliverable for Squad {sq}"

    day1_plan = operations_dir / "00_COMMAND_CENTER" / "DAY_1_STEP_BY_STEP_ACTION_PLAN.md"
    assert day1_plan.exists(), f"Missing {day1_plan}"
    assert "day 1" in text or "day-1" in text or "hold_for_monday_go_live" in text, (
        "Missing Day-1 launch plan alignment in DRAFT_SOCIAL_AND_OUTREACH"
    )

    readme = drafts_dir / "README.md"
    assert readme.exists(), f"Missing {readme}"
    readme_text = readme.read_text(encoding="utf-8")
    for folder in (
        "DRAFT_WEBSITE_PROTOTYPE",
        "DRAFT_SOCIAL_AND_OUTREACH",
        "DRAFT_GRANTS_STRATEGY",
        "DRAFT_B2B_POS_AND_PROMO_MOCKUPS",
        "DRAFT_DISASTER_REACTORS_REDESIGN",
    ):
        assert folder in readme_text, f"99_DRAFTS_SAMPLES_MOCKUPS/README.md missing index entry for {folder}"
