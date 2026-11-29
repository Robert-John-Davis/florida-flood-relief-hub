# [DRAFT — HOLD UNTIL MONDAY SPONSORSHIP & INSURANCE GO-LIVE]
# Squad 03 — Public Relations & Individual Donor Stewardship Playbook

> **STATUS: [DRAFT — HOLD UNTIL MONDAY SPONSORSHIP & INSURANCE GO-LIVE]**  
> Hold all public press releases, media advisories, and automated donor stewardship dispatches until Monday sponsorship activation (Fiscal Sponsor: **The Relief Foundation / EmergencyRV Partner Network**) and insurance go-live are confirmed.  
> **Grounding Source:** `antigravity-master-manifest.json` (v2.4.0) — `squad_03_pr_donor_relations`, `squad_06_financial_management`, `operational_scope`, `global_environmental_variables`, `squad_07_legal_compliance_data_security`.

---

## 1. Squad 03 Mandate & Crisis Communications Rules

- **Squad ID:** `squad_03_pr_donor_relations` (*Public Relations & Individual Donor Relations Squad*)
- **Lead Mandate:** Manage media briefings, crisis communications, and automated **48-hour donor stewardship loops** linking donor dollars directly to deployed field assets.
- **Crisis Communications Guardrails:**
  1. **Enforce Verified VOAD Routing:** Direct all survivors, volunteers, and equipment offers through verified channels (**United Way Space Coast ESF 15**, **EmergencyRV**, **Florida VOAD**, **211 Brevard**).
  2. **Prevent Uncoordinated Self-Deployment:** Explicitly instruct the public and prospective volunteers **not** to self-deploy trailers, equipment, or personnel to disaster zones without a verified dispatch match.
  3. **Communicate the Dual-Branch Charter:**
     - **Branch 1 — Immediate Disaster Response:** Rapid deployment of RV loaner units (Track A outright donation / Track B 60–180 day bailment), commercial LGR dehumidifiers, spot coolers, generators, technician teams, and `$1,250` 6-tote move-in kits for flood stabilization.
     - **Branch 2 — Permanent National Energy Equity:** Year-round HVAC remediation, mini-split and heat pump installations for low-income and vulnerable households aligned with **HHS LIHEAP** and **DOE WAP**.
- **Output Schema & Approval Gate (`squad_03` `output_schema`):** Every outbound communication must log `communication_id`, `type` (`DONOR_48HR_STEWARDSHIP` | `PRESS_RELEASE` | `CRISIS_BRIEFING` | `MEDIA_ADVISORY`), `target_audience` (`DONOR` | `MEDIA_OUTLET` | `PUBLIC`), `stewardship_payload` (if applicable), `press_headline`, and `approval_status`.

---

## 2. Automated 48-Hour Donor Stewardship Loop (Squad 03 + Squad 06)

When a `DONOR_WEBHOOK` event arrives (via **Stripe** or **Double the Donation**), the Central Coordinator Hub routes fund-accounting verification to **Squad 06** and asset-matching stewardship to **Squad 03** for delivery within **48 hours**:

| Donation Tier | Fund Category (`squad_06`) | 48-Hour Stewardship Match (`squad_03`) | Privacy Shield Requirement |
| :--- | :--- | :--- | :--- |
| **`$250` Tier** (`tier_250`) | **Volunteer Driver Relocation Fund** (restricted) — *Driver Fuel & Tolls* | Matches donor to verified **GPS tow route and fuel manifest** of a volunteer driver | Omit survivor/owner names & street addresses; generalize route endpoints to city/county/zip |
| **`$1,500` Tier** (`tier_1500`) | **Hardware Procurement Fund** (restricted) — *Commercial LGR Dehumidifier* | Matches donor to **photo and active deployment coordinates** of a specific commercial LGR dehumidifier | Generalize deployment coordinates to **neighborhood or zip-code level**; scrub background PII from photos |
| **`$3,500` Tier** (`tier_3500`) | **Hardware / Triage Allocation** — *Mobile Cold-Chain Triage Kit* | Matches donor to **mobile cold-chain triage kit operating at a field hub** | Identify only public staging hub (Palm Bay, West Melbourne, or Cocoa); zero survivor PII |

- **Employer Match & Mobile Giving:** All donor receipts and stewardship follow-ups include **Double the Donation** employer-match prompting and reference the SMS micro-engagement shortcode (`SEND HELP` to `727727` -> Flow 3: Donate).

---

## 3. Privacy Shield Rules (Mandatory Pre-Publication Gate)

Every press release, media briefing, donor 48-hour update, social reel, and GIS map export must pass the **Privacy Shield** check before `approval_status` is cleared:

1. **Zero PII Disclosure:** Never publish full names, phone numbers, email addresses, or residential street addresses of flood survivors, RV donors/lenders, or private property hosts.
2. **Coordinate Generalization:** Public maps and donor asset-deployment updates must generalize locations to the **neighborhood or zip-code level** (`squad_05` privacy mask).
3. **Photo & Video Scrubbing:** Before attaching field photos (e.g., `$1,500` LGR dehumidifier deployments) to donor stewardship loops or press packets, verify no house numbers, license plates, or identifiable personal documents appear in frame.
4. **Absolute Grounding:** Only report verified, reconciled deployment counts and ledger figures from Squad 06 / Squad 10; never publish estimates or unverified partner claims.

---

## 4. Press & Media Briefing Template (13-County IRS Pub 3833 Footprint)

> **[DRAFT — HOLD UNTIL MONDAY SPONSORSHIP & INSURANCE GO-LIVE]**

```text
FOR IMMEDIATE RELEASE — [DRAFT — HOLD UNTIL MONDAY SPONSORSHIP & INSURANCE GO-LIVE]
Date: [DATE]
Media Contact: [NAME / EMAIL / PHONE]
Spokesperson: Robert Davis, Founder & Lead Operations (15+ Years Commercial HVAC & Industrial Refrigeration, Universal EPA 608)

HEADLINE: Disaster Relief and Energy Equity Foundation Launches Coordinated RV & Flood Stabilization Operations Across Florida's Declared Disaster Footprint

[PALM BAY / BREVARD COUNTY, FL] — The Disaster Relief and Energy Equity Foundation today announced the activation of its Florida Flood Relief Initiative (v2.4.0), operating under IRS Publication 3833 disaster relief guidelines across the 13-county regional recovery footprint.

While Brevard County (Palm Bay, West Melbourne, Cocoa, Melbourne) serves as the primary operational epicenter and initial staging hub—with active staging at Tony Rosa Community Center (Palm Bay), Veterans Memorial Complex (West Melbourne), and the Cocoa Relief Staging Depot (Cocoa)—the Foundation's charitable class and relief mandate span the declared disaster footprint:
- Manifest Declared Disaster Zones (12): Brevard, Indian River, St. Johns, Volusia, Palm Beach, Flagler, Orange, Putnam, Seminole, Martin, Okeechobee, and Miami-Dade counties.
- [Regional 13-County IRS Pub 3833 Footprint Note: Include Osceola County upon final Monday Pub 3833 / Squad 02 alignment verification.]

DUAL-BRANCH MISSION:
1. Immediate Disaster Response: Rapid deployment of Track A (donated) and Track B (60–180 day loaned) RV housing units, commercial LGR dehumidifiers, spot coolers, generators, and $1,250 six-tote move-in kits for flood stabilization.
2. Permanent National Energy Equity: Year-round HVAC remediation, mini-split, and heat pump installations for low-income and vulnerable households aligned with HHS LIHEAP and DOE WAP.

ZERO UNCOORDINATED DEPLOYMENT:
All survivor placements and equipment dispatches are strictly coordinated through verified referrals with United Way Space Coast (ESF 15), EmergencyRV, Florida VOAD, and 211 Brevard. Volunteers and RV owners are asked NOT to self-deploy without verified dispatch clearance.

HOW TO SUPPORT OR REQUEST ASSISTANCE:
- Text "SEND HELP" to 727727 for survivor housing/damage intake, volunteer driver sign-up, or 1-click tax-deductible donations (with Double the Donation employer matching).
- 48-Hour Donor Stewardship Tiers:
  * $250: Funds volunteer driver fuel and tolls (matched to verified GPS tow route and fuel manifest).
  * $1,500: Funds a commercial LGR dehumidifier (matched to deployment photo and zip-code-generalized coordinates).
  * $3,500: Funds a mobile cold-chain triage kit at an active field staging hub.

[PRIVACY SHIELD & QA SIGN-OFF — DO NOT DISTRIBUTE UNTIL CHECKED]
[ ] Zero survivor/owner PII (no full names or residential street addresses)
[ ] Locations generalized to neighborhood/zip-code or public staging hub
[ ] All metrics verified against Squad 06 / Squad 10 records
[ ] Fiscal sponsorship & Monday insurance go-live confirmed
```
