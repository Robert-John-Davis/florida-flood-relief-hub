# [DRAFT] Disaster Reactors Dashboard — Google AI Studio & Stitch Export Specification

> **Status**: `[DRAFT — HOLD_FOR_MONDAY_GO_LIVE]`  
> **Target**: Google AI Studio / Stitch UI Generation & Component Scaffolding  
> **Backend**: FastAPI `2.4.0` (`disaster_reactors/main.py`) + SQLite (`disaster_reactors.db`)

---

## 1. Copy-Pasteable System Prompt for Google AI Studio / Stitch

```text
You are building the "Disaster Reactors — Central Coordinator Hub (v2.4.0)" web dashboard for the Disaster Relief and Energy Equity Foundation — Florida Flood Relief Initiative (Founder & Lead Ops: Robert Davis).

STRICT DESIGN DIRECTIVE:
Light mode only — do NOT use dark backgrounds, dark-mode surfaces (#08111E, #0F1C2E, #0B192C as container fills), or host CSS variables (var(--background), var(--card), var(--content), var(--foreground)). Every surface must use the Light Civic-Relief Palette below. Do NOT use a horizontal scrolling top tab bar (`overflow-x: auto`); use a collapsible 240px left sidebar with 3 grouped sections and a 56px light utility topbar.

DOMAIN & MANIFEST FACTS (100% FACTUAL — DO NOT FABRICATE):
- Initiative: Florida Flood Relief Initiative v2.4.0
- Pre-Launch Gate: HOLD_FOR_MONDAY_GO_LIVE (Fiscal Sponsorship + Track B Insurance Rider + FL Counsel Sign-Off)
- IRS Pub 3833 Scope: Indefinite Charitable Class across 13 Florida counties:
  - Primary Hardest-Hit & Staging (5): Brevard (Initial Staging Hub), Volusia, Indian River, St. Johns, Palm Beach
  - Declared Regional Recovery (8): Flagler, Orange, Seminole, Putnam, Osceola, Martin, Okeechobee, Miami-Dade
  - Priority Municipalities (6): Palm Bay, Cocoa, Melbourne, Sebastian, Hollywood, Fort Lauderdale
- 3 Brevard Staging Hubs:
  1. Tony Rosa Community Center (Palm Bay)
  2. Veterans Memorial Complex (West Melbourne)
  3. Cocoa Relief Staging Depot (Cocoa)
- Operational Constants:
  - SMS Shortcode: `SEND HELP` to `727727`
  - Donor Tiers: `$250`, `$1,500`, `$3,500`
  - 6-Tote Move-In Kit: `$1,250`
  - GSA Brevard Lodging Cap: `$166/night`
  - IRS Volunteer Mileage Rate: `$0.14/mi`
  - Track B RV Bailment Max Return: `May 24, 2027` (Pre-Memorial Day Prep)
  - Guardrails: Zero Uncoordinated Deployment (ESF 15 / EmergencyRV match required), Privacy Shield (zero PII in public reports/GIS), Phase 1 DBPR Licensing Boundary (portable stabilization gear only).
```

---

## 2. Light Civic-Relief Design Token Block

```css
:root {
  --bg: #F4F7FE;            /* Cool Sky Canvas */
  --surface: #FFFFFF;       /* Primary Card / Sidebar / Topbar Surface */
  --surface-muted: #F8FAFC; /* Secondary Card / Code Editor / Video Empty Stage */
  --ice: #EEF4FC;           /* Active Nav / Selected Row / GIS Map Canvas */
  --navy: #0B192C;          /* Primary Headings & Body Text ONLY (not dark bg) */
  --slate: #1E3E62;         /* Secondary Text / GIS Corridor Lines / Action Buttons */
  --orange: #FF6B00;        /* Primary CTA / Active Indicator / Brevard Beacon */
  --orange-hover: #E05E00;
  --teal: #0D9488;          /* Cleared / Verified Accent */
  --teal-bg: #CCFBF1;
  --amber: #D97706;         /* Hold / Warning Accent */
  --amber-bg: #FEF3C7;
  --red: #DC2626;           /* Critical Urgency 5 / Fail Accent */
  --red-bg: #FEE2E2;
  --border: #DCE4F0;        /* 1px Hairline Border */
  --muted: #52637A;         /* Muted Labels & Subtitles */
}
```

Typography:
- UI Font: `Inter` (`400`, `500`, `600`, `700`, `800`)
- Monospace Font: `JetBrains Mono` (`400`, `500`, `600`) for tracking codes, file paths, squad tags, and Markdown editor.

---

## 3. Layout Shell & Navigation Spec

1. **240px Collapsible Left Sidebar** (`68px` collapsed icon rail on desktop; slide-over drawer with backdrop on mobile `< 980px`):
   - **Brand Header** (`56px` height): Orange `DR` mark + `Disaster Reactors` + `Florida Flood Relief · v2.4.0`
   - **3 Grouped Sections**:
     1. **Command & Triage**: `Command Overview` (default landing view), `Video Review Queue` (with live count badge), `Public Survivor Intake`
     2. **Field & Fleet Ops**: `18-Point RV QA`, `Regional Footprint & GIS`
     3. **Docs & Coordination**: `Files, Forms & Packets`, `Asset & Prompt Editor`, `Squad Tasks & Notes`
   - **Sidebar Footer**: `HOLD_FOR_MONDAY_GO_LIVE` amber status pill.
2. **56px Light Utility Topbar** (`#FFFFFF`, `1px solid #DCE4F0`):
   - Left: Sidebar collapse/mobile drawer toggle + current section title & subtitle.
   - Right: `Cmd/Ctrl+K` Command Palette trigger button + modal overlay + 4 live KPI chips (`Submissions`, `Urgency 4–5`, `Open Tasks`, `Media MB`).
3. **Bento Command Overview** (default landing view):
   - 4 KPI Stat Cards (`Total Intake Submissions`, `Urgency 4–5 Triage`, `Open Squad Tasks`, `Stored Media & RV QA`).
   - Urgent Triage Spotlight (Urgency 4–5 submissions with 1-click jump to `Video Review Queue`).
   - Quick Coordinator Actions (Log Survivor Intake, Start 18-Pt RV QA, Open Day-1 Launch Packet, Add Squad Directive).
   - Squad Directives Snapshot (open Critical/High tasks).
   - 13-County Regional Corridor Mini-Card (3 Brevard staging hubs + financial/IRS constants).

---

## 4. Complete FastAPI API Contract (`disaster_reactors/main.py`)

| Method | Endpoint | Request / Query | Response JSON Schema |
|---|---|---|---|
| `GET` | `/api/health` | — | `{status, project, version, db_path, upload_dir, stats: {total_submissions, critical_active, open_suggestions, stored_media_files, stored_media_mb}}` |
| `POST` | `/api/intake` | `multipart/form-data`: `name`, `phone`, `address`, `county`, `submitter_category`, `urgency_score` (1–5), `damage_details`, `video?` (`.mp4/.mov/.webm`), `photos[]?` (`.jpg/.jpeg/.png/.webp`) | `{ok: true, submission: {...}}` |
| `GET` | `/api/submissions` | `?status=&min_urgency=` | `{submissions: [{id, tracking_code, name, phone, address, county, submitter_category, urgency_score, damage_details, video_filename, video_original_name, photos, video_url, photo_urls, status, coordinator_notes, created_at}]}` |
| `PATCH` | `/api/submissions/{id}` | `{status?, urgency_score?, coordinator_notes?}` | `{ok: true, submission: {...}}` |
| `DELETE` | `/api/submissions/{id}` | — | `{ok: true}` |
| `GET` | `/media/{filename}` | — | Binary video/image `FileResponse` |
| `GET` | `/api/inspections` | — | `{inspections: [{id, camper_number, asset_number, disposition, loan_start, loan_end, loan_days, owner_name, owner_phone, owner_email, owner_address, rv_year, rv_make, rv_model, plate, plate_state, tag_exp, vin, serial_no, dimensions, electrical_service, door_location, slideout_location, inspector_name, staging_hub, checklist, qa_signoff, defect_summary, created_at}]}` |
| `POST` | `/api/inspections` | `RVInspectionCreate` JSON (requires `camper_number`, `owner_name`, `checklist[]`) | `{ok: true, inspection: {...}}` |
| `DELETE` | `/api/inspections/{id}` | — | `{ok: true}` |
| `GET` | `/api/packs` | — | `{packs: [{filename, title, squad, description, exists, size_bytes, modified_at}]}` |
| `GET` | `/api/packs/{pack_name}` | — | `{filename, meta, content, modified_at}` |
| `PUT` | `/api/packs/{pack_name}` | `{content}` | `{ok: true, filename, size_bytes, modified_at}` |
| `GET` | `/api/suggestions` | `?squad_tag=&status=` | `{suggestions: [{id, title, content, squad_tag, priority, status, author, created_at, updated_at}]}` |
| `POST` | `/api/suggestions` | `{title, content, squad_tag, priority, author}` | `{ok: true, suggestion: {...}}` |
| `PATCH` | `/api/suggestions/{id}` | `{status?, priority?, squad_tag?}` | `{ok: true, suggestion: {...}}` |
| `DELETE` | `/api/suggestions/{id}` | — | `{ok: true}` |

---

## 5. View-by-View Component Specs (All 8 Views)

1. **Command Overview (`overviewTab`)**: 4-column KPI bento row + 12-column bento grid with Urgent Triage Spotlight, Quick Coordinator Actions, Squad Directives Snapshot, and 13-County Regional Corridor Mini-Card.
2. **Video Review Queue (`queueTab`)**: Master-detail 360px/1fr split. Left: status filter (`All`, `Pending Review`, `Verified - Dispatched`, `LGR / Tote 5 Queued`, `Resolved`) + clickable submission cards. Right: light `#F8FAFC` HTML5 `<video>` stage, photo thumbnail strip, metadata grid, triage `PATCH` form, and `DELETE` button.
3. **Public Survivor Intake (`intakeTab`)**: Centered 2-column multipart form with 13-county `<optgroup>` selector, Urgency 1–5 matrix, `SEND HELP → 727727` pill, video/photo upload dropzones, and automatic redirect to `Video Review Queue` on submit.
4. **18-Point RV QA (`qaTab`)**: 1fr/340px split. Left: Camper/Asset/Track A-B/Loan Dates + Owner Info + RV Specs + 18 checklist items across Zone A (1–9, with Awning Manual/Powered/N/A checkboxes), Zone B (10–13), Zone C (14–18) with PASS/FAIL radios & notes + Print button. Right: Saved Inspections history list from `/api/inspections` with delete.
5. **Regional Footprint & GIS (`regionalTab`)**: IRS Pub 3833 banner + 3-column county/municipality/hub cards + light `#EEF4FC` SVG corridor map with `#1E3E62` routes and `#FF6B00` Brevard staging beacon.
6. **Files, Forms & Packets (`filesTab`)**: 360px/1fr split of 14 `OPS_FILES` items with `All | Packet | Form | Draft` filter, packet drill-down links, Print, and Download `.md`.
7. **Asset & Prompt Editor (`editorTab`)**: 300px/1fr split wired to `/api/packs`. Light `#F8FAFC` monospace `<textarea>`, unsaved-changes dirty badge, Reload, and Save Changes (`PUT /api/packs/{pack_name}`).
8. **Squad Tasks & Notes (`suggestionsTab`)**: 360px/1fr split wired to `/api/suggestions`. Form with all 14 squad tags (`squad_00`–`squad_13`), priority selector, filterable directive cards with inline status `PATCH` and `DELETE`.
