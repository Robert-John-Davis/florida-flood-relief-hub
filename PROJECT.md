# Project: Florida Flood Relief Initiative — Multi-Squad Deliverables & Dashboard Redesign

## Architecture
- **Governing Spec**: `/home/antigravity/upload/antigravity-master-manifest.json` (`v2.4.0`, `2026-11-28`, Robert Davis)
- **Pre-Launch Gate**: `HOLD_FOR_MONDAY_GO_LIVE` (no external publishing, no live payment/SMS solicitation, no RV dispatch until Monday Fiscal Sponsorship + Track B Insurance Rider + FL Counsel Sign-Off).
- **Strict Grounding**: 100% factual to `antigravity-master-manifest.json`; zero fabricated data, zero PII disclosure.
- **Draft Separation**: All drafts, prototypes, and mockups live in `/home/antigravity/operations/99_DRAFTS_SAMPLES_MOCKUPS/` clearly labeled `[DRAFT]`.
- **Dashboard App**: `/home/antigravity/disaster_reactors/main.py` (FastAPI `2.4.0`) + `/home/antigravity/disaster_reactors/static/index.html` + `/home/antigravity/disaster_reactors.db` (SQLite3).

## Code Layout
- `/home/antigravity/operations/99_DRAFTS_SAMPLES_MOCKUPS/`
  - `README.md` (updated master index of all drafts & mockups)
  - `DRAFT_WEBSITE_PROTOTYPE/` (M1: viewable multi-section HTML/CSS/JS website & donation landing page)
  - `DRAFT_SOCIAL_AND_OUTREACH/` (M2: video scripts/storyboards, social posts, outreach idea bank, all-squad Day-1 readiness pack)
  - `DRAFT_GRANTS_STRATEGY/` (M3: sequenced grant matrix, readiness checklist, LOI drafts)
  - `DRAFT_B2B_POS_AND_PROMO_MOCKUPS/` (M4: B2B outreach, 7-POS round-up/match matrix, FL CCV consent template, viewable HTML/CSS business promo & thank-you mockups)
  - `DRAFT_DISASTER_REACTORS_REDESIGN/` (M5: standalone light preview + AI Studio / Stitch exportable prompt & component spec)
- `/home/antigravity/disaster_reactors/`
  - `main.py` (existing FastAPI backend — preserve API contracts)
  - `static/index.html` (M5: redesigned light/modern Sidebar + Bento Command Overview + all 8 views wired to `/api/*`)
- `/home/antigravity/tests_e2e/` (E2E Testing Track: opaque-box test harness & Tiers 1–4 test suite)

## Feature Inventory
Every Survey feature assigned a milestone (none unassigned).
| # | Feature | Description | Milestone | Source |
|---|---------|-------------|-----------|--------|
| 1 | Viewable Website & 5 Core Portals | Home/Mission Hub, Donate & Match, RV Owner Intake, Survivor Housing Intake, Volunteer Driver Sign-Up | M1 | survey |
| 2 | Interactive 12/13-County GIS Map | Privacy-masked county/zip flood & asset map with 3 Brevard staging hubs | M1 | survey |
| 3 | Real-Time Donation Meter + Double the Donation | Fund-segregated meter + employer match widget (`DRAFT / PREVIEW` mode) | M1 | survey |
| 4 | 3-Tier Crowdfunding & 48-Hr Stewardship | `$250`, `$1,500`, `$3,500` tiers with PII-scrubbed stewardship loop | M1 | survey |
| 5 | SMS Shortcode CTA | `Text SEND HELP to 727727` with 3 mobile flows | M1 | survey |
| 6 | Privacy, Legal & Compliance Disclaimers | `HOLD_FOR_MONDAY_GO_LIVE` banner, Dual-Branch, Zero Uncoordinated Deployment, DBPR, Do-Not-Donate, FDACS-10100 | M1 | survey |
| 7 | 30s/60s Short-Form Video Pipeline | Storyboards & scripts (`0:00-0:60`) with PII clearance gates | M2 | survey |
| 8 | Winter Storage Hack Campaign Alignment | Fix 17-point -> 15-point inspection typo across drafts | M2 | survey |
| 9 | Daily 3-Slot Cadence & Cross-Squad Hooks | Morning/Midday/Evening posts + Squads 01/10/11/13 hooks | M2 | survey |
| 10 | Creative Outreach Idea Bank | Community, RV owner, faith/civic, and local partner outreach ideas | M2 | survey |
| 11 | All-Squad Day-1 Readiness & Index | Squads 01, 06, 07, 09, 10, 11, 12 Day-1 deliverables + `DAY_1_STEP_BY_STEP_ACTION_PLAN.md` alignment + `99_DRAFTS_SAMPLES_MOCKUPS/README.md` | M2 | survey |
| 12 | Florida Disaster Fund Strategy | Volunteer Florida Foundation VOAD/MOU & Long-Term Recovery tracks | M3 | survey |
| 13 | FEMA PA Category B & CDBG-DR Strategy | 44 CFR 206 / 2 CFR 200 readiness, PNP facility/pass-through paths | M3 | survey |
| 14 | HHS LIHEAP & DOE WAP Strategy | Branch 2 Energy Equity via FloridaCommerce / CAAs + DBPR Class A/B | M3 | survey |
| 15 | Corporate Foundations Matrix & LOIs | Generac Gives, Home Depot/Lowe's, Marriott Serve360, Hilton, AAON | M3 | survey |
| 16 | B2B Outreach Pitch Packets & Scripts | Cooper & Hunter, Generac, AAON, Whynter, Pilot, WEX, Marriott/Hilton, local businesses | M4 | survey |
| 17 | POS Round-Up & Donation Match Matrix | Exact setup, fees, settlement & caveats for Square, Clover, Toast, Shopify POS, Stripe Terminal, Lightspeed X-Series, NCR/Aloha | M4 | survey |
| 18 | Florida CCV Legal Compliance | `Fla. Stat. § 496.414`, FDACS-10100, Written CCV Consent & 3-Year Accounting template | M4 | survey |
| 19 | 4 Business Promotion & Thank-You Mockups | Viewable HTML/CSS mockups: Website Sponsor Card, Social Shoutout, Printable Counter/Window QR Flyer, Digital/Receipt Badge | M4 | survey |
| 20 | Dashboard Light Civic-Relief Palette | Replace dark host vars & dark blocks with `#F4F7FE`, `#FFFFFF`, `#0B192C`, `#1E3E62`, `#FF6B00` | M5 | survey |
| 21 | Dashboard Modern Sidebar + Bento Layout | 240px grouped left sidebar, 56px light topbar, Bento Overview, `Cmd+K`, `18-Point RV QA` wired to `/api/inspections`, `Files & Forms` in `static/index.html` | M5 | survey |
| 22 | AI Studio / Stitch Export Spec & Preview | Standalone light preview + self-contained AI Studio / Stitch prompt & API contract spec | M5 | survey |

## Milestones
| # | Name | Scope | Dependencies | Status |
|---|------|-------|-------------|--------|
| M1 | Website & Donation Landing Page Prototype | Viewable HTML/CSS/JS website + donation landing page (`F1–F6`) in `99_DRAFTS_SAMPLES_MOCKUPS/DRAFT_WEBSITE_PROTOTYPE/` | none | DONE |
| M2 | Social Media, Outreach & All-Squad Day-1 Pack | Video scripts, social posts, outreach idea bank, 15-pt typo fix, all-squad Day-1 readiness (`F7–F11`) in `99_DRAFTS_SAMPLES_MOCKUPS/DRAFT_SOCIAL_AND_OUTREACH/` | none | DONE |
| M3 | Grants Research, Strategy & LOI Drafts | Sequenced grant matrix, 2 CFR 200 / FEMA / LIHEAP / WAP / FL Disaster Fund / Corporate LOI drafts (`F12–F15`) in `99_DRAFTS_SAMPLES_MOCKUPS/DRAFT_GRANTS_STRATEGY/` | none | DONE |
| M4 | B2B Outreach, POS Round-Up & Promo Mockups | B2B pitches, 7-POS round-up/match matrix, FL CCV consent template, 4 viewable business promo mockups (`F16–F19`) in `99_DRAFTS_SAMPLES_MOCKUPS/DRAFT_B2B_POS_AND_PROMO_MOCKUPS/` | none | DONE |
| M5 | Disaster Reactors Dashboard Redesign & AI Studio Spec | Bright/modern `disaster_reactors/static/index.html` + standalone preview & AI Studio/Stitch spec (`F20–F22`) | none | DONE |
| E2E | E2E Testing Track | Independent opaque-box E2E test suite (Tiers 1–4) in `/home/antigravity/tests_e2e/` + `TEST_INFRA.md` + `TEST_READY.md` | none (parallel) | DONE |
| Final | Final Milestone (E2E Pass + Tier 5 Hardening) | Pass 100% of E2E tests (Tiers 1–4) + Tier 5 adversarial coverage hardening | M1, M2, M3, M4, M5, E2E | DONE |

## Interface Contracts
### FastAPI Backend ↔ Redesigned Dashboard (`M5`)
- `GET /api/health` -> `{status, db_path, upload_dir, total_submissions, critical_active, open_suggestions, stored_media_files, stored_media_mb}`
- `POST /api/intake` -> multipart form (`name, phone, address, county, submitter_category, urgency_score, damage_details, video?, photos[]?`)
- `GET /api/submissions?status=&min_urgency=` / `PATCH /api/submissions/{id}` / `DELETE /api/submissions/{id}`
- `GET /api/inspections` / `POST /api/inspections` / `DELETE /api/inspections/{id}`
- `GET /api/packs` / `GET /api/packs/{pack_name}` / `PUT /api/packs/{pack_name}`
- `GET /api/suggestions` / `POST /api/suggestions` / `PATCH /api/suggestions/{id}` / `DELETE /api/suggestions/{id}`
- `GET /media/{filename}`

### Manifest Factual Constants (M1–M5 & E2E)
- Brand Palette: `#0B192C` (Navy), `#1E3E62` (Slate), `#FF6B00` (Emergency Orange), `#F4F7FE` (Cool Sky/Grey)
- Donor Tiers: `$250`, `$1,500`, `$3,500`; 6-Tote Kit: `$1,250`; GSA Brevard Lodging Cap: `$166/night`; IRS Volunteer Mileage: `$0.14/mi`
- SMS Shortcode: `SEND HELP` to `727727`
- Staging Hubs: Tony Rosa Community Center (Palm Bay), Veterans Memorial Complex (West Melbourne), Cocoa Relief Staging Depot (Cocoa)
- Gate: `HOLD_FOR_MONDAY_GO_LIVE` (Fiscal Sponsorship + Track B Insurance Rider + FL Counsel Sign-Off)
