# E2E Test Infrastructure — Florida Flood Relief Initiative

## 1. Philosophy & Scope
- **Methodology**: Opaque-box, requirement-driven end-to-end verification against `/home/antigravity/.agents/teamwork/ORIGINAL_REQUEST.md`, `/home/antigravity/PROJECT.md` (Features **F1–F22**), and `/home/antigravity/upload/antigravity-master-manifest.json` (`v2.4.0`).
- **Strict Isolation**: Tests MUST NEVER mutate `/home/antigravity/disaster_reactors.db`, `/home/antigravity/uploads/`, or `/home/antigravity/squad_*.md`. All FastAPI API tests run against an isolated `tmp_path` copy of the SQLite database, temporary upload directory, and temporary pack copies via `TestClient` (or ephemeral `uvicorn` subprocess).
- **Zero Mocks of Target Deliverables**: Tests inspect actual generated HTML/CSS/JS, Markdown documents, SQLite/FastAPI responses, and manifest schemas on disk.

## 2. Environment & Runner
- **Test Framework**: `pytest` (executed via `/home/antigravity/tests_e2e/run_e2e.sh` or `python3 -m pytest /home/antigravity/tests_e2e/`).
- **Dependencies**: `pytest`, `fastapi`, `starlette`, `httpx2` (for `fastapi.testclient.TestClient`), `jsonschema`, Python stdlib (`html.parser`, `sqlite3`, `re`, `pathlib`, `json`).
- **Directory Layout**:
  - `/home/antigravity/tests_e2e/conftest.py` — Shared fixtures (manifest loader, isolated FastAPI `TestClient` with temp DB/uploads/packs, HTML link/syntax validators, PII/compliance scanners).
  - `/home/antigravity/tests_e2e/test_website_prototype.py` — **F1–F6** (Website & Donation Landing Page).
  - `/home/antigravity/tests_e2e/test_social_and_day1.py` — **F7–F11** (Social Media, Outreach & Day-1 Readiness).
  - `/home/antigravity/tests_e2e/test_grants_strategy.py` — **F12–F15** (Grants Research, Strategy & LOIs).
  - `/home/antigravity/tests_e2e/test_b2b_pos_and_mockups.py` — **F16–F19** (B2B Outreach, 7-POS Round-Up Matrix, FL CCV & 4 Promo Mockups).
  - `/home/antigravity/tests_e2e/test_dashboard_and_api.py` — **F20–F22** (Disaster Reactors FastAPI + Light Sidebar/Bento UI + AI Studio/Stitch Spec).
  - `/home/antigravity/tests_e2e/test_cross_feature_and_scenarios.py` — **Tiers 2, 3, and 4** (Boundary/Corner Cases, Cross-Feature Combinations, Real-World End-to-End Scenarios).
  - `/home/antigravity/tests_e2e/run_e2e.sh` — Single-command runner.

## 3. 4-Tier Test Methodology

### Tier 1 — Feature Coverage (F1–F22)
Verifies every feature in `PROJECT.md` has its required artifacts, content, structure, and API behavior:
- **F1–F6 (Website & Donation Prototype)**:
  - Viewable HTML/CSS/JS entrypoints in `99_DRAFTS_SAMPLES_MOCKUPS/DRAFT_WEBSITE_PROTOTYPE/`, valid HTML structure, zero broken local `href`/`src` links.
  - All 5 portals present (Home/Mission Hub, Donate & Match, RV Owner Intake, Survivor Housing Intake, Volunteer Driver Sign-Up).
  - 12/13-county GIS map + all 3 Brevard staging hubs (`Tony Rosa Community Center`, `Veterans Memorial Complex`, `Cocoa Relief Staging Depot`).
  - 3 donor tiers (`$250`, `$1,500`, `$3,500`), `$1,250` 6-tote kit, Double the Donation integration, `SEND HELP` to `727727`.
  - `HOLD_FOR_MONDAY_GO_LIVE` / `[DRAFT]` disclaimers, Dual-Branch charter, Zero Uncoordinated Deployment, DBPR boundary, Do-Not-Donate list, FDACS-10100.
- **F7–F11 (Social, Outreach & Day-1 Readiness)**:
  - 30s/60s video scripts (`0:00–0:60`), `compliance_pii_cleared` / PII gates.
  - `15-point` inspection consistency across `99_DRAFTS_SAMPLES_MOCKUPS/` (zero `17-point` / `17-pt` typos).
  - Daily 3-slot cadence + cross-squad hooks (`squad_01`, `squad_10`, `squad_11`, `squad_13`).
  - Creative outreach idea bank & all-squad Day-1 readiness (`01, 06, 07, 09, 10, 11, 12`) aligned with `DAY_1_STEP_BY_STEP_ACTION_PLAN.md`.
  - `99_DRAFTS_SAMPLES_MOCKUPS/README.md` indexes all 5 milestone draft folders.
- **F12–F15 (Grants Strategy)**:
  - Florida Disaster Fund (`Volunteer Florida Foundation`, VOAD/MOU + Long-Term Recovery tracks).
  - FEMA PA Category B (`44 CFR` Part `206`, `2 CFR 200`, PNP facility/pass-through) & CDBG-DR.
  - HHS LIHEAP & DOE WAP (`10 CFR` Part `440`, `FloridaCommerce` / CAAs, DBPR Class A/B).
  - Corporate Foundations & LOIs (`Generac`, `Home Depot`/`Lowe's`, `Marriott`/`Hilton` with `$166/night` GSA Brevard cap, `AAON`), `[DRAFT]` labeled.
- **F16–F19 (B2B, POS Round-Up & Promo Mockups)**:
  - B2B outreach packets (`Cooper & Hunter`, `Generac`, `AAON`, `Whynter`, `Pilot`, `WEX`, `Marriott`/`Hilton`).
  - All 7 POS systems accurately documented (`Square` has NO native round-up; `Clover` uses App Market e.g. `Donate at Checkout`; `Toast` uses `AOGF` / `toast.org`; `Shopify POS`; `Stripe Terminal`; `Lightspeed`; `NCR`/`Aloha`).
  - Florida CCV legal compliance (`Fla. Stat. § 496.414`, `FDACS-10100`, written consent, 3-year accounting).
  - 4 viewable HTML promo mockups (Website Sponsor Card, Social Shoutout, Printable Counter/Window QR Flyer, Digital/Receipt Badge) with valid HTML and `[DRAFT]`/`MOCKUP` labels.
- **F20–F22 (Disaster Reactors Dashboard & API)**:
  - `disaster_reactors/main.py` endpoints (`/api/health`, `/api/intake`, `/api/submissions`, `/api/inspections`, `/api/packs`, `/api/suggestions`) via isolated `TestClient`.
  - `disaster_reactors/static/index.html` uses light `#F4F7FE` / `#FFFFFF` palette, `#0B192C` / `#1E3E62` / `#FF6B00`, NO `overflow-x: auto` top tab slide bar, NO `var(--background)` dark host vars.
  - Sidebar navigation + Bento overview + `18-Point RV QA` wired to `/api/inspections` + `Files & Forms`.
  - Standalone light preview + AI Studio / Stitch exportable prompt & API spec in `DRAFT_DISASTER_REACTORS_REDESIGN/`.

### Tier 2 — Boundary & Corner Cases
- Zero PII leaks (no real SSNs, personal phone numbers like `555-`, unmasked street addresses in public GIS/promo mockups).
- Pre-launch gate enforcement (`HOLD_FOR_MONDAY_GO_LIVE` / `[DRAFT]` present across all external-facing drafts).
- API boundary checks: invalid urgency scores (e.g., `0` or `6`), invalid pack names (path traversal `../`), nonexistent submission/inspection IDs (`404`), and unsupported media extensions (`400`).

### Tier 3 — Cross-Feature Combinations
- Manifest constants (`#0B192C`, `#1E3E62`, `#FF6B00`, `#F4F7FE`, `727727`, `SEND HELP`, 3 Brevard hubs, `$250`/`$1,500`/`$3,500`, `$1,250`, `$166/night`) remain consistent across Website (`M1`), Social (`M2`), Grants (`M3`), B2B/Mockups (`M4`), and Dashboard (`M5`).
- FastAPI `ALLOWED_PACKS` and `static/index.html` API calls align with `main.py` routes and AI Studio/Stitch spec (`F22`).

### Tier 4 — Real-World Application Scenarios
- **Scenario A (Survivor Intake -> Triage -> Cleanup)**: Submit a survivor intake via `POST /api/intake` with photo/fields, verify `GET /api/submissions`, update status/notes via `PATCH /api/submissions/{id}`, verify `GET /api/health` stats update, and delete cleanly.
- **Scenario B (RV Bailment 18-Point QA Lifecycle)**: Create an RV inspection via `POST /api/inspections`, retrieve via `GET /api/inspections`, verify checklist JSON round-trip, delete via `DELETE /api/inspections/{id}`.
- **Scenario C (Squad Directive & Pack Edit Lifecycle)**: Create/update/delete a squad suggestion via `/api/suggestions` and read/update a whitelisted squad pack via `/api/packs/{pack_name}` in the isolated temp workspace.
