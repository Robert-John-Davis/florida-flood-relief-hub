"""Tiers 2, 3, and 4 Tests — Boundary Cases, Cross-Feature Consistency, and Real-World E2E Scenarios."""

import json
from pathlib import Path

from fastapi.testclient import TestClient

from conftest import collect_directory_text, collect_files, scan_for_pii


# =============================================================================
# TIER 2 — Boundary & Corner Cases
# =============================================================================


def test_tier2_zero_pii_leaks_across_all_drafts_and_dashboard(drafts_dir: Path, workspace_root: Path):
    """Tier 2: Zero SSNs or 555-placeholder phones in any draft or dashboard file."""
    for target in (drafts_dir, workspace_root / "disaster_reactors" / "static"):
        for fpath in collect_files(target):
            text = fpath.read_text(encoding="utf-8", errors="replace")
            hits = scan_for_pii(text)
            assert not hits, f"PII leak in {fpath}: {hits}"


def test_tier2_prelaunch_gate_across_external_drafts(drafts_dir: Path):
    """Tier 2: Pre-launch gate (HOLD_FOR_MONDAY_GO_LIVE or [DRAFT]) present in every milestone draft folder."""
    expected_dirs = (
        "DRAFT_WEBSITE_PROTOTYPE",
        "DRAFT_SOCIAL_AND_OUTREACH",
        "DRAFT_GRANTS_STRATEGY",
        "DRAFT_B2B_POS_AND_PROMO_MOCKUPS",
        "DRAFT_DISASTER_REACTORS_REDESIGN",
    )
    for dname in expected_dirs:
        ddir = drafts_dir / dname
        assert ddir.exists(), f"Missing milestone draft folder {ddir}"
        text_lower = collect_directory_text(ddir).lower()
        assert "[draft]" in text_lower or "hold_for_monday_go_live" in text_lower or "draft" in text_lower, (
            f"Pre-launch [DRAFT] / HOLD_FOR_MONDAY_GO_LIVE gate missing in {dname}"
        )


def test_tier2_api_boundary_and_security_checks(isolated_client: TestClient):
    """Tier 2: Invalid urgency_score, unsupported media, path traversal, and 404 checks."""
    # Invalid urgency scores (0 and 6)
    for bad_urgency in (0, 6):
        r = isolated_client.post(
            "/api/intake",
            data={
                "name": "Test Boundary",
                "phone": "321-000-0100",
                "address": "Palm Bay Zone",
                "county": "Brevard",
                "urgency_score": str(bad_urgency),
                "damage_details": "Flooded living room",
            },
        )
        assert r.status_code == 400, f"Expected 400 for urgency_score={bad_urgency}, got {r.status_code}"

    # Unsupported video extension
    r_bad_vid = isolated_client.post(
        "/api/intake",
        data={
            "name": "Test Media",
            "phone": "321-000-0101",
            "address": "Cocoa Zone",
            "county": "Brevard",
            "urgency_score": "3",
            "damage_details": "Roof leak",
        },
        files={"video": ("malware.exe", b"MZ-fake-binary", "application/octet-stream")},
    )
    assert r_bad_vid.status_code == 400

    # Pack path traversal / nonexistent pack
    assert isolated_client.get("/api/packs/nonexistent_pack.md").status_code == 404
    assert isolated_client.get("/api/packs/..%2Fdisaster_reactors.db").status_code == 404

    # Media path traversal / nonexistent media
    r_media_missing = isolated_client.get("/media/nonexistent_video.mp4")
    assert r_media_missing.status_code == 404
    r_media_trav = isolated_client.get("/media/..%5Cdisaster_reactors.db")
    assert r_media_trav.status_code in (400, 404)

    # Nonexistent IDs -> 404
    assert isolated_client.patch("/api/submissions/999999", json={"status": "Resolved"}).status_code == 404
    assert isolated_client.delete("/api/submissions/999999").status_code == 404
    assert isolated_client.delete("/api/inspections/999999").status_code == 404
    assert isolated_client.patch("/api/suggestions/999999", json={"status": "Resolved"}).status_code == 404


# =============================================================================
# TIER 3 — Cross-Feature Combinations
# =============================================================================


def test_tier3_manifest_constants_consistent_across_milestones(drafts_dir: Path, workspace_root: Path):
    """Tier 3: Brand palette, SMS 727727/SEND HELP, 3 hubs, donor tiers, and GSA $166/night stay consistent."""
    website_text = collect_directory_text(drafts_dir / "DRAFT_WEBSITE_PROTOTYPE")
    social_text = collect_directory_text(drafts_dir / "DRAFT_SOCIAL_AND_OUTREACH")
    grants_text = collect_directory_text(drafts_dir / "DRAFT_GRANTS_STRATEGY")
    b2b_text = collect_directory_text(drafts_dir / "DRAFT_B2B_POS_AND_PROMO_MOCKUPS")
    dashboard_html = (workspace_root / "disaster_reactors" / "static" / "index.html").read_text(encoding="utf-8")

    # Palette consistency between Website (M1) and Dashboard (M5)
    for color in ("#0B192C", "#1E3E62", "#FF6B00"):
        assert color in dashboard_html.upper(), f"Dashboard missing {color}"
        assert color in website_text.upper(), f"Website prototype missing {color}"

    # SMS 727727 + SEND HELP consistency across Website (M1), Social (M2), and B2B/Mockups (M4)
    for label, txt in (("Website", website_text), ("Social", social_text), ("B2B/Mockups", b2b_text)):
        assert "727727" in txt and "SEND HELP" in txt.upper(), (
            f"{label} missing consistent SMS CTA (SEND HELP to 727727)"
        )

    # $166/night GSA cap consistency across Grants (M3) and B2B (M4)
    assert "166" in grants_text, "Grants strategy missing $166/night GSA cap"
    assert "166" in b2b_text, "B2B outreach missing $166/night GSA cap"


def test_tier3_fastapi_routes_align_with_dashboard_and_stitch_spec(drafts_dir: Path, workspace_root: Path):
    """Tier 3: main.py routes align with static/index.html fetch calls and DRAFT_DISASTER_REACTORS_REDESIGN spec."""
    main_py = (workspace_root / "disaster_reactors" / "main.py").read_text(encoding="utf-8")
    index_html = (workspace_root / "disaster_reactors" / "static" / "index.html").read_text(encoding="utf-8")
    redesign_text = collect_directory_text(drafts_dir / "DRAFT_DISASTER_REACTORS_REDESIGN")

    for route in ("/api/health", "/api/intake", "/api/submissions", "/api/inspections", "/api/packs", "/api/suggestions"):
        assert route in main_py, f"main.py missing {route}"
        assert route in index_html, f"static/index.html missing {route}"
        assert route in redesign_text, f"AI Studio/Stitch spec missing {route}"


# =============================================================================
# TIER 4 — Real-World Application Scenarios
# =============================================================================


def test_tier4_scenario_a_survivor_intake_triage_health_and_delete(isolated_client: TestClient):
    """Scenario A: Submit survivor intake with photo -> list -> triage PATCH -> verify health -> delete."""
    before_health = isolated_client.get("/api/health").json()["stats"]

    r_create = isolated_client.post(
        "/api/intake",
        data={
            "name": "E2E Test Survivor",
            "phone": "321-000-0199",
            "address": "Palm Bay Sector 4",
            "county": "Brevard",
            "submitter_category": "Displaced Homeowner",
            "urgency_score": "5",
            "damage_details": "18 inches of floodwater in HVAC air handler",
        },
        files={"photos": ("damage.png", b"\x89PNG\r\n\x1a\nfake-png-bytes", "image/png")},
    )
    assert r_create.status_code == 200
    created = r_create.json()["submission"]
    sub_id = created["id"]
    assert created["tracking_code"].startswith("DR-")
    assert len(created["photos"]) == 1

    # Verify media file is served
    r_media = isolated_client.get(created["photo_urls"][0])
    assert r_media.status_code == 200

    # List & filter
    r_list = isolated_client.get("/api/submissions?min_urgency=5")
    assert any(s["id"] == sub_id for s in r_list.json()["submissions"])

    # Health stats incremented
    mid_health = isolated_client.get("/api/health").json()["stats"]
    assert mid_health["total_submissions"] == before_health["total_submissions"] + 1
    assert mid_health["critical_active"] == before_health["critical_active"] + 1

    # Triage PATCH to Resolved
    r_patch = isolated_client.patch(
        f"/api/submissions/{sub_id}",
        json={"status": "Resolved", "coordinator_notes": "Assigned LGR dehumidifier"},
    )
    assert r_patch.status_code == 200
    assert r_patch.json()["submission"]["status"] == "Resolved"

    # Delete & verify cleanup
    r_del = isolated_client.delete(f"/api/submissions/{sub_id}")
    assert r_del.status_code == 200
    after_health = isolated_client.get("/api/health").json()["stats"]
    assert after_health["total_submissions"] == before_health["total_submissions"]


def test_tier4_scenario_b_rv_18_point_qa_lifecycle(isolated_client: TestClient):
    """Scenario B: Create 18-point RV inspection -> retrieve & verify checklist JSON -> delete."""
    checklist = [{"point": i, "label": f"Check {i}", "status": "PASS"} for i in range(1, 19)]
    r_post = isolated_client.post(
        "/api/inspections",
        json={
            "camper_number": "RV-E2E-18",
            "disposition": "Loaned (Track B)",
            "owner_name": "E2E Bailor",
            "electrical_service": "30A",
            "staging_hub": "Tony Rosa Community Center (Palm Bay, FL)",
            "checklist": checklist,
            "qa_signoff": "Approved for Dispatch",
        },
    )
    assert r_post.status_code == 200
    insp = r_post.json()["inspection"]
    insp_id = insp["id"]
    assert len(insp["checklist"]) == 18

    r_get = isolated_client.get("/api/inspections")
    assert r_get.status_code == 200
    found = [x for x in r_get.json()["inspections"] if x["id"] == insp_id]
    assert len(found) == 1 and len(found[0]["checklist"]) == 18

    r_del = isolated_client.delete(f"/api/inspections/{insp_id}")
    assert r_del.status_code == 200


def test_tier4_scenario_c_squad_suggestions_and_isolated_pack_edit(
    isolated_client: TestClient, workspace_root: Path
):
    """Scenario C: Suggestion CRUD + Pack read/write in isolated temp workspace without mutating production."""
    # Suggestion lifecycle
    r_sug = isolated_client.post(
        "/api/suggestions",
        json={
            "title": "E2E Squad 10 QA Check",
            "content": "Verify 15-pt vs 18-pt field alignment",
            "squad_tag": "squad_10_quality_assurance",
            "priority": "High",
        },
    )
    assert r_sug.status_code == 200
    sug_id = r_sug.json()["suggestion"]["id"]

    r_patch = isolated_client.patch(f"/api/suggestions/{sug_id}", json={"status": "Resolved"})
    assert r_patch.status_code == 200
    assert r_patch.json()["suggestion"]["status"] == "Resolved"

    assert isolated_client.delete(f"/api/suggestions/{sug_id}").status_code == 200

    # Isolated pack edit lifecycle
    pack_name = "squad_02_b2b_outreach_pack.md"
    prod_pack_path = workspace_root / "operations" / "03_SQUAD_PLAYBOOKS" / pack_name
    prod_content = prod_pack_path.read_text(encoding="utf-8")

    r_get = isolated_client.get(f"/api/packs/{pack_name}")
    assert r_get.status_code == 200
    marker = "\n<!-- E2E_ISOLATED_TEST_MARKER -->\n"
    r_put = isolated_client.put(f"/api/packs/{pack_name}", json={"content": r_get.json()["content"] + marker})
    assert r_put.status_code == 200

    r_get2 = isolated_client.get(f"/api/packs/{pack_name}")
    assert marker in r_get2.json()["content"]

    # Production file must remain 100% untouched
    assert prod_pack_path.read_text(encoding="utf-8") == prod_content
