"""Tier 5 Adversarial Coverage Hardening — Security, Boundaries, Parity, Pre-Launch Gate & Wiring."""

import json
import re
from collections import Counter
from pathlib import Path
from typing import Set

from fastapi.testclient import TestClient

from conftest import collect_directory_text, collect_files, find_17_point_typos


def _extract_html_ids(html_text: str) -> list:
    return re.findall(r'\bid=["\']([^"\']+)["\']', html_text)


def test_t5_xss_and_sqli_payloads_roundtrip_and_escaping(
    isolated_client: TestClient, workspace_root: Path
):
    """Tier 5: XSS/SQLi payloads round-trip safely without SQL execution; dashboard uses escapeHtml()."""
    xss = "<script>alert('xss')</script><img src=x onerror=alert(1)>"
    sqli = "'; DROP TABLE submissions; SELECT * FROM sqlite_master; --"

    # 1. Intake + PATCH
    r_in = isolated_client.post(
        "/api/intake",
        data={
            "name": xss,
            "phone": "321-000-0199",
            "address": "Brevard Safe Zone",
            "county": "Brevard",
            "urgency_score": "4",
            "damage_details": sqli,
        },
    )
    assert r_in.status_code == 200, r_in.text
    sub = r_in.json()["submission"]
    assert sub["name"] == xss
    assert sub["damage_details"] == sqli
    sub_id = sub["id"]

    r_patch = isolated_client.patch(
        f"/api/submissions/{sub_id}",
        json={"coordinator_notes": f"{xss} {sqli}"},
    )
    assert r_patch.status_code == 200, r_patch.text
    assert r_patch.json()["submission"]["coordinator_notes"] == f"{xss} {sqli}"

    # Verify submissions table still intact
    r_list = isolated_client.get("/api/submissions")
    assert r_list.status_code == 200
    assert any(s["id"] == sub_id for s in r_list.json()["submissions"])

    # 2. Suggestions
    r_sug = isolated_client.post(
        "/api/suggestions",
        json={
            "title": xss,
            "content": sqli,
            "squad_tag": "squad_10_quality_assurance",
            "priority": "High",
        },
    )
    assert r_sug.status_code == 200, r_sug.text
    sug = r_sug.json()["suggestion"]
    assert sug["title"] == xss
    assert sug["content"] == sqli

    # 3. Inspections
    r_insp = isolated_client.post(
        "/api/inspections",
        json={
            "camper_number": "RV-T5-XSS",
            "owner_name": xss,
            "defect_summary": sqli,
            "checklist": [{"item": 1, "status": "Pass"}],
        },
    )
    assert r_insp.status_code == 200, r_insp.text
    insp = r_insp.json()["inspection"]
    assert insp["owner_name"] == xss
    assert insp["defect_summary"] == sqli

    # Cleanup
    assert isolated_client.delete(f"/api/submissions/{sub_id}").status_code == 200
    assert isolated_client.delete(f"/api/suggestions/{sug['id']}").status_code == 200
    assert isolated_client.delete(f"/api/inspections/{insp['id']}").status_code == 200

    # 4. Dashboard static/index.html escapeHtml() check
    index_html = (workspace_root / "disaster_reactors" / "static" / "index.html").read_text(
        encoding="utf-8"
    )
    assert "function escapeHtml(" in index_html
    for field in ("s.name", "s.address", "s.damage_details", "s.coordinator_notes", "t.title", "q.owner_name"):
        assert f"escapeHtml({field}" in index_html, f"Expected escapeHtml({field}...) in static/index.html"


def test_t5_media_upload_edge_cases_and_delete_cleanup(isolated_client: TestClient):
    """Tier 5: Video/photo edge cases, atomic rollback on partial failure, and DELETE cleanup."""
    import disaster_reactors.main as main_mod

    # Ensure isolated upload dir starts empty
    assert list(main_mod.UPLOAD_DIR.glob("*")) == []

    # 1. 0-byte video -> 400
    r_empty_vid = isolated_client.post(
        "/api/intake",
        data={
            "name": "Empty Vid",
            "phone": "321-000-0101",
            "address": "Palm Bay",
            "damage_details": "Flooded garage",
        },
        files={"video": ("empty.mp4", b"", "video/mp4")},
    )
    assert r_empty_vid.status_code == 400

    # 2. Double extension .mp4.exe -> 400
    r_double_ext = isolated_client.post(
        "/api/intake",
        data={
            "name": "Double Ext",
            "phone": "321-000-0102",
            "address": "Palm Bay",
            "damage_details": "Flooded garage",
        },
        files={"video": ("clip.mp4.exe", b"MZ-bad", "application/octet-stream")},
    )
    assert r_double_ext.status_code == 400

    # 3. Disallowed photo extensions (.svg, .html) -> 400
    for bad_photo, mime in (("xss.svg", "image/svg+xml"), ("page.html", "text/html")):
        r_bad_photo = isolated_client.post(
            "/api/intake",
            data={
                "name": "Bad Photo",
                "phone": "321-000-0103",
                "address": "Cocoa",
                "damage_details": "Water intrusion",
            },
            files=[("photos", (bad_photo, b"<svg>bad</svg>", mime))],
        )
        assert r_bad_photo.status_code == 400, f"Expected 400 for {bad_photo}"

    # 4. Partial failure: valid .mp4 + invalid .exe photo -> 400 with ZERO orphan files left
    r_partial = isolated_client.post(
        "/api/intake",
        data={
            "name": "Partial Failure",
            "phone": "321-000-0104",
            "address": "Melbourne",
            "damage_details": "Partial upload test",
        },
        files=[
            ("video", ("valid_clip.mp4", b"FAKE-MP4-BYTES-1234", "video/mp4")),
            ("photos", ("good.jpg", b"FAKE-JPG-BYTES", "image/jpeg")),
            ("photos", ("payload.exe", b"MZ-EXE-BYTES", "application/octet-stream")),
        ],
    )
    assert r_partial.status_code == 400
    assert list(main_mod.UPLOAD_DIR.glob("*")) == [], "Orphan media files left after failed intake!"
    assert isolated_client.get("/api/health").json()["stats"]["stored_media_files"] == 0

    # 5. Uppercase .MP4 and .JPG + multi-photo -> 200, /media/ serving, and DELETE cleanup
    r_ok = isolated_client.post(
        "/api/intake",
        data={
            "name": "Upper Case",
            "phone": "321-000-0105",
            "address": "West Melbourne",
            "county": "Brevard",
            "urgency_score": "5",
            "damage_details": "2ft standing water",
        },
        files=[
            ("video", ("WALKTHROUGH.MP4", b"MP4-TEST-PAYLOAD", "video/mp4")),
            ("photos", ("FRONT.JPG", b"JPG-1-PAYLOAD", "image/jpeg")),
            ("photos", ("kitchen.png", b"PNG-2-PAYLOAD", "image/png")),
        ],
    )
    assert r_ok.status_code == 200, r_ok.text
    sub = r_ok.json()["submission"]
    assert sub["video_url"] is not None
    assert len(sub["photo_urls"]) == 2

    # Serve video and photos via /media/
    r_vid = isolated_client.get(sub["video_url"])
    assert r_vid.status_code == 200
    assert r_vid.content == b"MP4-TEST-PAYLOAD"
    assert "video/mp4" in r_vid.headers.get("content-type", "")

    for purl in sub["photo_urls"]:
        rp = isolated_client.get(purl)
        assert rp.status_code == 200

    assert isolated_client.get("/api/health").json()["stats"]["stored_media_files"] == 3

    # Delete submission -> removes all 3 media files
    assert isolated_client.delete(f"/api/submissions/{sub['id']}").status_code == 200
    assert list(main_mod.UPLOAD_DIR.glob("*")) == []
    assert isolated_client.get("/api/health").json()["stats"]["stored_media_files"] == 0
    assert isolated_client.get(sub["video_url"]).status_code == 404


def test_t5_api_validation_boundaries_and_ordering(isolated_client: TestClient):
    """Tier 5: Input validation boundaries, filtering, ordering, and 404 edge cases."""
    # Whitespace-only POST /api/intake -> 400
    for field in ("name", "phone", "address", "damage_details"):
        payload = {
            "name": "Valid Name",
            "phone": "321-000-0200",
            "address": "Palm Bay",
            "damage_details": "Flood damage",
        }
        payload[field] = "   \t\n  "
        r = isolated_client.post("/api/intake", data=payload)
        assert r.status_code == 400, f"Expected 400 for whitespace-only {field}"

    # Create two submissions with different urgencies to test PATCH bounds, filtering, ordering
    r1 = isolated_client.post(
        "/api/intake",
        data={
            "name": "Low Urgency",
            "phone": "321-000-0201",
            "address": "Cocoa",
            "urgency_score": "2",
            "damage_details": "Minor leak",
        },
    )
    r2 = isolated_client.post(
        "/api/intake",
        data={
            "name": "High Urgency",
            "phone": "321-000-0202",
            "address": "Palm Bay",
            "urgency_score": "5",
            "damage_details": "Severe flooding",
        },
    )
    assert r1.status_code == 200 and r2.status_code == 200
    id1 = r1.json()["submission"]["id"]
    id2 = r2.json()["submission"]["id"]

    # PATCH urgency out of bounds (0, 6) -> 400
    for bad in (0, 6):
        rp = isolated_client.patch(f"/api/submissions/{id1}", json={"urgency_score": bad})
        assert rp.status_code == 400, f"Expected 400 for PATCH urgency_score={bad}"

    # Ordering: urgency_score DESC, id DESC
    subs = isolated_client.get("/api/submissions").json()["submissions"]
    pairs = [(s["urgency_score"], s["id"]) for s in subs]
    assert pairs == sorted(pairs, reverse=True), f"Expected urgency DESC, id DESC, got {pairs}"

    # Filtering by min_urgency and status
    high_subs = isolated_client.get("/api/submissions?min_urgency=5").json()["submissions"]
    assert all(s["urgency_score"] >= 5 for s in high_subs)
    assert any(s["id"] == id2 for s in high_subs)
    assert all(s["id"] != id1 for s in high_subs)

    isolated_client.patch(f"/api/submissions/{id1}", json={"status": "Resolved"})
    resolved = isolated_client.get("/api/submissions?status=Resolved").json()["submissions"]
    assert any(s["id"] == id1 for s in resolved)
    assert all(s["status"] == "Resolved" for s in resolved)

    # Blank suggestion fields -> 400
    assert (
        isolated_client.post(
            "/api/suggestions",
            json={"title": "   ", "content": "Valid", "squad_tag": "squad_01_logistics_supply_chain"},
        ).status_code
        == 400
    )
    assert (
        isolated_client.post(
            "/api/suggestions",
            json={"title": "Valid", "content": "   ", "squad_tag": "squad_01_logistics_supply_chain"},
        ).status_code
        == 400
    )
    assert (
        isolated_client.post(
            "/api/suggestions",
            json={"title": "Valid", "content": "Valid", "squad_tag": "   "},
        ).status_code
        == 400
    )

    # Suggestions squad_tag filter
    sugs = isolated_client.get(
        "/api/suggestions?squad_tag=squad_01_logistics_supply_chain"
    ).json()["suggestions"]
    assert all(s["squad_tag"] == "squad_01_logistics_supply_chain" for s in sugs)

    # Blank inspection fields -> 400
    assert (
        isolated_client.post(
            "/api/inspections",
            json={"camper_number": "   ", "owner_name": "Valid Owner"},
        ).status_code
        == 400
    )
    assert (
        isolated_client.post(
            "/api/inspections",
            json={"camper_number": "RV-100", "owner_name": "   "},
        ).status_code
        == 400
    )

    # Empty/whitespace PUT /api/packs/... -> 400 and preserves existing content
    pack_name = "squad_02_b2b_outreach_pack.md"
    orig_content = isolated_client.get(f"/api/packs/{pack_name}").json()["content"]
    assert isolated_client.put(f"/api/packs/{pack_name}", json={"content": ""}).status_code == 400
    assert isolated_client.put(f"/api/packs/{pack_name}", json={"content": "  \n\t "}).status_code == 400
    assert isolated_client.get(f"/api/packs/{pack_name}").json()["content"] == orig_content

    # 404s
    assert isolated_client.delete("/api/suggestions/999999").status_code == 404
    assert isolated_client.put("/api/packs/nonexistent.md", json={"content": "test"}).status_code == 404

    # Cleanup
    isolated_client.delete(f"/api/submissions/{id1}")
    isolated_client.delete(f"/api/submissions/{id2}")


def test_t5_path_traversal_and_pack_whitelist_hardening(isolated_client: TestClient):
    """Tier 5: Path traversal and non-whitelisted pack access are blocked."""
    for bad_media in ("..%2Fmain.py", "%2e%2e", "..%2F..%2FPROJECT.md"):
        r = isolated_client.get(f"/media/{bad_media}")
        assert r.status_code in (400, 404), f"Unexpected {r.status_code} for /media/{bad_media}"

    for bad_pack in ("PROJECT.md", "..%2F..%2Fetc%2Fpasswd", "disaster_reactors.db"):
        r_get = isolated_client.get(f"/api/packs/{bad_pack}")
        assert r_get.status_code == 404, f"Expected 404 for GET /api/packs/{bad_pack}"
        r_put = isolated_client.put(f"/api/packs/{bad_pack}", json={"content": "blocked"})
        assert r_put.status_code == 404, f"Expected 404 for PUT /api/packs/{bad_pack}"


def test_t5_frontend_fetch_contract_parity_with_fastapi_routes(workspace_root: Path):
    """Tier 5: Every fetch('/api/...') in static/index.html matches a registered FastAPI route."""
    import disaster_reactors.main as main_mod

    index_html = (workspace_root / "disaster_reactors" / "static" / "index.html").read_text(
        encoding="utf-8"
    )
    # Match fetch('/api/...') or fetch(`/api/...`, optionally with options object containing method
    fetch_matches = re.finditer(
        r"fetch\(\s*(['`])(/api/[^'`]+)\1(?:\s*,\s*\{([^}]*)\})?",
        index_html,
    )

    registered_routes = []
    for route in main_mod.app.routes:
        path = getattr(route, "path", None)
        methods = getattr(route, "methods", set()) or set()
        if path and path.startswith("/api/"):
            # Convert FastAPI path template like /api/submissions/{sub_id} -> regex
            pattern = "^" + re.sub(r"\{[^}]+\}", r"[^/]+", path) + "$"
            registered_routes.append((re.compile(pattern), methods))

    found_calls = 0
    for m in fetch_matches:
        found_calls += 1
        raw_url = m.group(2)
        opts = m.group(3) or ""
        # Strip query string and replace JS ${...} template vars with a dummy segment
        path_only = raw_url.split("?", 1)[0]
        norm_path = re.sub(r"\$\{[^}]+\}", "123", path_only)
        method_m = re.search(r"method\s*:\s*['\"]([A-Z]+)['\"]", opts)
        method = method_m.group(1) if method_m else "GET"

        matched = any(
            rx.match(norm_path) and method in methods for rx, methods in registered_routes
        )
        assert matched, f"Frontend fetch({method} {raw_url!r}) does not match any FastAPI route"

    assert found_calls >= 10, f"Expected at least 10 /api/ fetch calls in index.html, found {found_calls}"


def test_t5_per_file_prelaunch_gate_and_zero_live_payment_triggers(drafts_dir: Path):
    """Tier 5: Every individual draft file has a pre-launch gate and zero live payment/TODO strings."""
    files = collect_files(drafts_dir, extensions=(".md", ".html", ".js", ".json"))
    assert files, "No draft files found"

    forbidden = ("pk_live_", "sk_live_", "checkout.stripe.com", "TODO", "FIXME", "LOREM IPSUM")
    for fpath in files:
        text = fpath.read_text(encoding="utf-8", errors="replace")
        upper = text.upper()
        has_gate = any(
            marker in upper
            for marker in ("[DRAFT]", "DRAFT", "MOCKUP", "HOLD_FOR_MONDAY_GO_LIVE")
        )
        assert has_gate, f"Missing pre-launch gate marker in {fpath.relative_to(drafts_dir)}"

        for bad in forbidden:
            if bad in ("TODO", "FIXME", "LOREM IPSUM"):
                assert bad not in upper, f"Forbidden placeholder {bad!r} in {fpath.relative_to(drafts_dir)}"
            else:
                assert bad not in text, f"Forbidden live payment trigger {bad!r} in {fpath.relative_to(drafts_dir)}"

    donate_html = (drafts_dir / "DRAFT_WEBSITE_PROTOTYPE" / "donate.html").read_text(
        encoding="utf-8"
    )
    assert 'id="meter-total-display">$0<' in donate_html
    assert 'id="donate-hero-live">$0<' in donate_html


def test_t5_manifest_deep_factual_and_math_precision(
    manifest: dict, drafts_dir: Path, workspace_root: Path
):
    """Tier 5: Manifest math, statutory identifiers, Do-Not-Donate count, hubs, and zero 17-pt regressions."""
    # 1. 06_SQUAD_08_PROPOSAL_PAYLOADS.json valid JSON
    payloads_path = drafts_dir / "DRAFT_GRANTS_STRATEGY" / "06_SQUAD_08_PROPOSAL_PAYLOADS.json"
    payloads = json.loads(payloads_path.read_text(encoding="utf-8"))
    assert isinstance(payloads, list) and len(payloads) >= 1

    # 2. 6-tote math from manifest: 240+180+260+220+160+190 == 1250
    squads = {s["squad_id"]: s for s in manifest["specialized_squads"]}
    s1_rules = squads["squad_01_logistics_supply_chain"]["operational_rules"]
    tote_budgets = [v["budget"] for v in s1_rules["six_tote_manifest"].values()]
    assert len(tote_budgets) == 6
    assert sum(tote_budgets) == 1250.0
    assert manifest["global_environmental_variables"]["SIX_TOTE_UNIT_BUDGET"] == 1250.0

    # 3. 8 Do-Not-Donate items
    assert len(s1_rules["strict_do_not_donate_guardrails"]) == 8

    # 4. Exact manifest constants across drafts / manifest
    all_drafts_text = collect_directory_text(drafts_dir)
    g_vars = manifest["global_environmental_variables"]
    assert g_vars["COOPER_HUNTER_HQ"] == "3550 NW 113th Ct, Doral, FL 33178"
    assert "3550 NW 113th Ct, Doral, FL 33178" in all_drafts_text
    assert g_vars["FL_SUNBIZ_STATUS"] == "PENDING_FILE_70"
    assert g_vars["IRS_FORM_1023_TYPE"] == "FULL_1023_600_FEE"
    assert g_vars["FL_SALES_TAX_EXEMPTION"] == "FL_FORM_DR5_PENDING_APPROVAL"
    assert "FDACS-10100" in all_drafts_text
    assert "496.414" in all_drafts_text
    assert "$166" in all_drafts_text
    assert "$0.14" in all_drafts_text

    # 5. 3 Brevard hubs in dashboard
    dashboard_html = (workspace_root / "disaster_reactors" / "static" / "index.html").read_text(
        encoding="utf-8"
    )
    for hub in ("Tony Rosa Community Center", "Veterans Memorial Complex", "Cocoa"):
        assert hub in dashboard_html, f"Missing Brevard hub {hub!r} in static/index.html"

    # 6. Zero 17-pt / 17-point regressions
    assert find_17_point_typos(drafts_dir) == []
    assert find_17_point_typos(workspace_root / "disaster_reactors" / "static") == []


def test_t5_markdown_links_html_ids_and_js_dom_wiring(drafts_dir: Path, workspace_root: Path):
    """Tier 5: Relative Markdown links resolve, zero duplicate HTML IDs, all getElementById() exist."""
    # 1. Relative Markdown links
    broken_md = []
    for md in collect_files(drafts_dir, extensions=(".md",)):
        text = md.read_text(encoding="utf-8", errors="replace")
        for m in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", text):
            target = m.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:", "tel:", "sms:", "#")):
                continue
            clean = target.split("#", 1)[0].split("?", 1)[0].strip()
            if not clean:
                continue
            if not (md.parent / clean).resolve().exists():
                broken_md.append(f"{md.relative_to(drafts_dir)} -> {target}")
    assert not broken_md, f"Broken relative Markdown links: {broken_md}"

    # 2. Duplicate HTML IDs across all HTML files
    html_files = [
        workspace_root / "disaster_reactors" / "static" / "index.html",
        *collect_files(drafts_dir, extensions=(".html", ".htm")),
    ]
    for hf in html_files:
        ids = _extract_html_ids(hf.read_text(encoding="utf-8"))
        dups = [k for k, v in Counter(ids).items() if v > 1]
        assert not dups, f"Duplicate HTML id(s) in {hf}: {dups}"

    # 3. Every document.getElementById('...') exists in its HTML DOM
    # 3a. static/index.html
    dash_html = (workspace_root / "disaster_reactors" / "static" / "index.html").read_text(
        encoding="utf-8"
    )
    dash_ids: Set[str] = set(_extract_html_ids(dash_html))
    for ref in re.findall(r"document\.getElementById\(['\"]([^'\"]+)['\"]\)", dash_html):
        assert ref in dash_ids, f"static/index.html getElementById({ref!r}) missing from DOM"

    # 3b. DRAFT_DISASTER_REACTORS_REDESIGN/index.html
    redesign_html = (
        drafts_dir / "DRAFT_DISASTER_REACTORS_REDESIGN" / "index.html"
    ).read_text(encoding="utf-8")
    redesign_ids: Set[str] = set(_extract_html_ids(redesign_html))
    for ref in re.findall(r"document\.getElementById\(['\"]([^'\"]+)['\"]\)", redesign_html):
        assert ref in redesign_ids, f"REDESIGN/index.html getElementById({ref!r}) missing from DOM"

    # 3c. DRAFT_WEBSITE_PROTOTYPE/app.js against index.html + donate.html
    web_dir = drafts_dir / "DRAFT_WEBSITE_PROTOTYPE"
    web_ids: Set[str] = set(
        _extract_html_ids((web_dir / "index.html").read_text(encoding="utf-8"))
    ) | set(
        _extract_html_ids((web_dir / "donate.html").read_text(encoding="utf-8"))
    )
    app_js = (web_dir / "app.js").read_text(encoding="utf-8")
    for ref in re.findall(r"document\.getElementById\(['\"]([^'\"]+)['\"]\)", app_js):
        assert ref in web_ids, f"DRAFT_WEBSITE_PROTOTYPE/app.js getElementById({ref!r}) missing from DOM"
