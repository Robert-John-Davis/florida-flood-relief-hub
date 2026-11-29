# Florida Flood Relief Initiative — Website & Donation Landing Page Prototype `[DRAFT]`

**Status:** `HOLD_FOR_MONDAY_GO_LIVE` (Pre-Launch Draft — Pending Fiscal Sponsorship + Track B Insurance Rider + Florida Counsel Sign-Off)  
**Governing Spec:** `/home/antigravity/upload/antigravity-master-manifest.json` (`v2.4.0`) & `/home/antigravity/operations/02_POLICIES_AND_LEGAL/CORE_OPERATIONAL_POLICIES.md`  
**Milestone:** M1 (`F1–F6`)

---

## Files Included

1. **`index.html`** — Public Relief Hub & 5-Portal Switcher (`Home / Mission Hub`, `Donate & Matching Engine`, `RV Owner Intake`, `Survivor Housing Intake`, `Volunteer Driver Sign-Up`), interactive 12/13-county privacy-masked Florida GIS map, SMS shortcode CTA (`SEND HELP` to `727727`), and full legal/compliance disclosures.
2. **`donate.html`** — Dedicated Donation & Corporate Match Landing Page featuring the segregated Real-Time Donation & Match Meter (initialized strictly at `$0` verified live raised with an interactive `[PREVIEW SIMULATOR]`), Double the Donation employer match widget preview (`DRAFT / PREVIEW` mode), 3-tier crowdfunding (`$250`, `$1,500`, `$3,500`) with 48-hour PII-scrubbed stewardship loop, SMS shortcode preview, and full disclosures.
3. **`styles.css`** — Shared Vanilla CSS design system using the exact manifest brand palette (`#0B192C` Navy, `#1E3E62` Steel, `#FF6B00` Emergency Orange, `#F4F7FE` Cool Sky/Grey) and offline system font stack.
4. **`app.js`** — 100% offline-capable Vanilla JS powering the 5-portal switcher, `squad_05` JSON payload schema validator (`[DRAFT PREVIEW — NO LIVE SUBMISSION]`), interactive GIS county/hub inspector and layer filters, donation meter simulator, Double the Donation preview lookup, and SMS flow previews.

---

## How to View Locally

This prototype has **zero external CDN dependencies** and works 100% offline:

- **Option 1 (Direct File Open):** Open `index.html` or `donate.html` directly in any modern browser via `file://`.
- **Option 2 (Local HTTP Server):**
  ```bash
  cd /home/antigravity/operations/99_DRAFTS_SAMPLES_MOCKUPS/DRAFT_WEBSITE_PROTOTYPE
  python3 -m http.server 8080
  ```
  Then open `http://localhost:8080/index.html` or `http://localhost:8080/donate.html`.

---

## Manifest Grounding Checklist

- [x] **Gate Banner:** `DRAFT — HOLD FOR MONDAY GO-LIVE` prominently displayed on both `index.html` and `donate.html`.
- [x] **Exact Palette:** `#0B192C`, `#1E3E62`, `#FF6B00`, `#F4F7FE`.
- [x] **5-Portal Switcher:** Home/Mission Hub, Donate & Matching Engine (`donate.html`), RV Owner Intake (Track A vs Track B 60–180 day bailment), Survivor Housing Intake (damage, utilities, owner consent), Volunteer Driver Sign-Up (GVWR, hitch class, brake controller).
- [x] **`squad_05` Schema Validator:** All intake forms validate required fields and output `portal_event_id`, `module`, `data_payload`, `target_hub_dispatch` marked `[DRAFT PREVIEW — NO LIVE SUBMISSION]`.
- [x] **12/13-County GIS Map:** All 12 manifest counties (`Brevard`, `Indian River`, `St. Johns`, `Volusia`, `Palm Beach`, `Flagler`, `Orange`, `Putnam`, `Seminole`, `Martin`, `Okeechobee`, `Miami-Dade`) + `Osceola` badged `Pending Monday Pub 3833 / Squad 02 Alignment` + 3 Brevard Staging Hubs (`Tony Rosa Community Center (Palm Bay, FL)`, `Veterans Memorial Complex (West Melbourne, FL)`, `Cocoa Relief Staging Depot (Cocoa, FL)`) + Privacy Shield notice.
- [x] **Factuality Lock (`$0` Live):** Donation meter initialized at `$0` verified live raised (`Pre-Launch Draft — HOLD_FOR_MONDAY_GO_LIVE`), with `[PREVIEW SIMULATOR]` for testing fund breakdowns (`Volunteer Driver Relocation Fund`, `Hardware Procurement Fund`, `Move-In Kits $1,250 6-Tote Unit Budget`).
- [x] **3-Tier Crowdfunding & 48-Hr Stewardship:** `$250`, `$1,500`, `$3,500` tiers + Double the Donation preview + `Text SEND HELP to 727727` (3 flows).
- [x] **Compliance Guardrails:** Dual-Branch Charter, Zero Uncoordinated Deployment (United Way Space Coast ESF 15 / EmergencyRV / 211 Brevard / Florida VOAD), IRS Pub 3833, Phase 1 DBPR licensing boundary, 8-item Strict Do-Not-Donate list, FDACS-10100 / Charleston Principles, and canonical **15-point RV QA inspection**.
