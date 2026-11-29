"""Tier 1 Feature Tests — F20–F22: Disaster Reactors Dashboard Redesign & FastAPI Backend (M5)."""

from pathlib import Path

from fastapi.testclient import TestClient

from conftest import (
    collect_directory_text,
    collect_files,
    find_broken_local_links,
    parse_html_file,
)


def _index_html(workspace_root: Path) -> Path:
    return workspace_root / "disaster_reactors" / "static" / "index.html"


def _redesign_dir(drafts_dir: Path) -> Path:
    return drafts_dir / "DRAFT_DISASTER_REACTORS_REDESIGN"


def test_f20_dashboard_light_civic_relief_palette_and_no_dark_slidebar(workspace_root: Path):
    """F20: static/index.html uses light #F4F7FE/#FFFFFF palette, #0B192C/#1E3E62/#FF6B00, NO overflow-x: auto tab bar, NO dark var(--background)."""
    idx = _index_html(workspace_root)
    assert idx.exists(), f"Missing {idx}"
    html = idx.read_text(encoding="utf-8")
    html_upper = html.upper()

    for color in ("#F4F7FE", "#FFFFFF", "#0B192C", "#1E3E62", "#FF6B00"):
        assert color in html_upper, f"Missing required light civic-relief palette color {color} in static/index.html"

    assert "var(--background)" not in html, "Dark host CSS var(--background) must be removed from static/index.html"
    assert "overflow-x: auto" not in html.lower() and "overflow-x:auto" not in html.lower(), (
        "Legacy horizontal top tab slide bar (overflow-x: auto) must be removed from static/index.html"
    )


def test_f21_dashboard_sidebar_bento_views_and_api_wiring(workspace_root: Path):
    """F21: Sidebar navigation + Bento overview + Cmd+K + 18-Point RV QA wired to /api/inspections + Files & Forms."""
    idx = _index_html(workspace_root)
    parsed = parse_html_file(idx)
    assert "html" in parsed.tags and "body" in parsed.tags, "static/index.html must be valid HTML"
    broken = find_broken_local_links(idx)
    assert not broken, f"Broken local links in static/index.html: {broken}"

    html = idx.read_text(encoding="utf-8")
    html_lower = html.lower()

    assert "sidebar" in html_lower or "<aside" in html_lower, "Missing left sidebar navigation"
    assert "bento" in html_lower or "overview" in html_lower, "Missing Bento Command Overview"
    assert "cmd+k" in html_lower or "metaKey" in html or "ctrlKey" in html, "Missing Cmd+K command palette shortcut"
    assert "18-point" in html_lower or "18 point" in html_lower, "Missing 18-Point RV QA view"
    assert "/api/inspections" in html, "18-Point RV QA must be wired to /api/inspections"
    assert "/api/submissions" in html, "Dashboard must be wired to /api/submissions"
    assert "/api/packs" in html, "Dashboard must be wired to /api/packs"
    assert "/api/suggestions" in html, "Dashboard must be wired to /api/suggestions"
    assert "files" in html_lower and "forms" in html_lower, "Missing Files & Forms view"


def test_f21_fastapi_endpoints_via_isolated_client(isolated_client: TestClient):
    """F21: FastAPI main.py endpoints (/api/health, /api/submissions, /api/inspections, /api/packs, /api/suggestions) respond cleanly."""
    r_root = isolated_client.get("/")
    assert r_root.status_code == 200

    r_health = isolated_client.get("/api/health")
    assert r_health.status_code == 200
    h = r_health.json()
    assert h["status"] == "online"
    assert "stats" in h
    for key in ("total_submissions", "critical_active", "open_suggestions", "stored_media_files", "stored_media_mb"):
        assert key in h["stats"], f"Missing stats.{key} in /api/health"

    r_subs = isolated_client.get("/api/submissions")
    assert r_subs.status_code == 200
    assert isinstance(r_subs.json().get("submissions"), list)

    r_insp = isolated_client.get("/api/inspections")
    assert r_insp.status_code == 200
    assert isinstance(r_insp.json().get("inspections"), list)

    r_packs = isolated_client.get("/api/packs")
    assert r_packs.status_code == 200
    packs = r_packs.json().get("packs", [])
    assert len(packs) == 4
    assert all(p.get("exists") for p in packs)

    r_sug = isolated_client.get("/api/suggestions")
    assert r_sug.status_code == 200
    assert len(r_sug.json().get("suggestions", [])) >= 3


def test_f22_ai_studio_stitch_spec_and_standalone_preview(drafts_dir: Path):
    """F22: Standalone light preview HTML + AI Studio / Stitch exportable prompt & API spec in DRAFT_DISASTER_REACTORS_REDESIGN/."""
    rdir = _redesign_dir(drafts_dir)
    assert rdir.exists() and rdir.is_dir(), f"Missing {rdir}"

    html_files = collect_files(rdir, extensions=(".html", ".htm"))
    assert len(html_files) >= 1, "Expected standalone light preview HTML in DRAFT_DISASTER_REACTORS_REDESIGN"
    for hf in html_files:
        parsed = parse_html_file(hf)
        assert "html" in parsed.tags or "body" in parsed.tags
        assert not find_broken_local_links(hf)

    text = collect_directory_text(rdir)
    text_lower = text.lower()
    assert "ai studio" in text_lower or "stitch" in text_lower, (
        "Missing AI Studio / Stitch exportable prompt & component spec"
    )
    for endpoint in ("/api/health", "/api/submissions", "/api/inspections", "/api/packs", "/api/suggestions"):
        assert endpoint in text, f"AI Studio / Stitch spec missing API contract endpoint {endpoint}"
