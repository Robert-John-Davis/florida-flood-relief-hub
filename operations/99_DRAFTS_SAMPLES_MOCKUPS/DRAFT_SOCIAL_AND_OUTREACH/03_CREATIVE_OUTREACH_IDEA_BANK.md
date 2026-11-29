# [DRAFT — HOLD_FOR_MONDAY_GO_LIVE — FOR FOUNDER REVIEW BEFORE OFFERING] Creative Outreach Idea Bank

> **Status:** `[DRAFT — HOLD_FOR_MONDAY_GO_LIVE — FOR FOUNDER REVIEW BEFORE OFFERING]`  
> **Built For:** `squad_12_innovation_cross_squad_lab`, `squad_03_pr_donor_relations`, `squad_04_social_media_content`, `squad_13_merch_mobile_engagement`  
> **Governing Spec:** `/home/antigravity/upload/antigravity-master-manifest.json` (`v2.4.0`)  
> **Pre-Launch Gate:** Do **NOT** publish externally, solicit live funds/SMS, or dispatch RVs/volunteers until Gate 0 (`Fiscal Sponsorship Active` + `FDACS-10100` + `Track B Disaster Insurance Rider` + `FL Counsel Sign-Off`) is cleared on Monday.

---

## Global Guardrails (Apply to Every Outreach Idea Below)

1. **Zero Uncoordinated Deployment:** Never dispatch equipment, volunteers, or RVs without verified referral matching from **United Way Space Coast (ESF 15)** or **EmergencyRV**.
2. **Privacy Shield:** Zero PII disclosure in public flyers, social posts, newsletters, or GIS maps (generalize to neighborhood/ZIP code; no full survivor names or residential street addresses).
3. **Phase 1 DBPR Licensing Boundary:** Unlicensed staff and volunteers are strictly restricted to portable stabilization gear only (portable LGR dehumidifiers, spot coolers, generators). Permanent central HVAC work, breaker drops, or sewer taps are forbidden without **Florida DBPR Certified Class A/B** licensing.
4. **FDACS-10100 & FL CCV Compliance:** Any commercial co-venture (CCV), point-of-sale round-up, or public solicitation must wait until active Fiscal Sponsorship + **FDACS-10100** registration and written CCV consent (`Fla. Stat. § 496.414`) are in place.
5. **Strict Do-Not-Donate List:** No used clothing, loose bedding, used furniture, standard household toilet paper, powder detergents, glass containers, opened/expired goods, or bleach packed inside sealed buckets.

---

## Channel 1: RV Parks & Winter Storage Lots (CO, WY, Midwest, Northeast)

### Idea 1A — "Zero-Rent Winter" Lot-Manager Referral Sheet & Winter Storage Hack Flyers
- **Target Audience:** Private RV storage lot managers, self-storage operators, and winterized boat/RV facilities in CO, WY, Midwest, and Northeast where owners pay $100–$300/month ($600–$1,200/winter).
- **Hook / Angle:** *"Turn idle winter storage bays into tax-deductible or insured Florida relief—and save your tenants $600–$1,200 in cold-weather lot rent while keeping their rigs out of snow and ice."* Present a clean 1-page comparison of **Track A** (outright 501(c)(3) donation via EmergencyRV) vs. **Track B** (60–180 day fixed-term bailment with disaster insurance rider and 15-point QA inspection).
- **Required Pre-Launch Gate:** `HOLD_FOR_MONDAY_GO_LIVE` (Track B Disaster Insurance Rider + FL Counsel sign-off on `02_TRACK_B_BAILMENT_AGREEMENT_DRAFT.md` + Fiscal Sponsorship active).
- **Guardrails:** Zero Uncoordinated Deployment (units route only to Tony Rosa Community Center, Veterans Memorial Complex, or Cocoa Relief Staging Depot for ESF-15 matched placement); Privacy Shield (no survivor addresses on lot flyers); FDACS-10100 active before public distribution.
- **Sample `squad_12` JSON Payload:**
```json
{
  "innovation_id": "INNOV-OUTREACH-01A",
  "proposal_type": "COMMUNITY_IDEA_EVALUATION",
  "target_squad": "squad_04_social_media_content",
  "proposal_details": {
    "channel": "RV Parks & Winter Storage Lots",
    "regions": ["CO", "WY", "Midwest", "Northeast"],
    "assets": ["Winter Storage Hack 1-Pager", "Lot-Manager Track A vs Track B Referral Sheet"],
    "tracks": ["TRACK_A_DONATION", "TRACK_B_LOAN"],
    "gate": "HOLD_FOR_MONDAY_GO_LIVE"
  },
  "expected_impact": "Convert idle winterized travel trailers into insured 60-180 day Track B loaner units or Track A donations while saving owners $600-$1,200/winter."
}
```

### Idea 1B — "Sponsor My Fuel South" Rear-Banner Tow Convoy Tie-In
- **Target Audience:** Regional RV dealerships, hitch/brake shops, and storage lots along I-70, I-80, I-75, and I-95 corridors.
- **Hook / Angle:** Every departing Track A/B rig carries a **Squad 13** rear RV banner (*"Sponsor My Fuel to Florida | 100% Tax-Deductible | Scan to Fund This Haul"*) linking via dynamic QR code to the `$250` Driver Fuel & Tolls tier. Storage lots that refer 2+ rigs receive a co-branded digital thank-you badge after Monday go-live.
- **Required Pre-Launch Gate:** `HOLD_FOR_MONDAY_GO_LIVE` (Fiscal Sponsorship + FDACS-10100 + Squad 06 Volunteer Driver Relocation Fund active).
- **Guardrails:** Zero Uncoordinated Deployment (only dispatched rigs with verified Squad 01 manifest & driver ID); Privacy Shield (QR links to public `$250` tier, zero survivor PII); IRS Accountable Plan (`$0.14/mi` vs receipt-backed actuals, `$166/night` Brevard lodging cap).
- **Sample `squad_12` JSON Payload:**
```json
{
  "innovation_id": "INNOV-OUTREACH-01B",
  "proposal_type": "OPERATIONAL_OPTIMIZATION",
  "target_squad": "squad_13_merch_mobile_engagement",
  "proposal_details": {
    "channel": "RV Parks & Winter Storage Lots",
    "asset": "Rear RV Fuel Banner ($250 Tier Dynamic QR)",
    "restricted_fund": "Volunteer Driver Relocation Fund",
    "gate": "HOLD_FOR_MONDAY_GO_LIVE"
  },
  "expected_impact": "Offsets haul fuel and toll costs per dispatched rig via $250 donor stewardship loops within 48 hours."
}
```

---

## Channel 2: Snowbird Clubs & 55+ / Seasonal RV Communities

### Idea 2A — "Snowbird-to-Survivor" RV Bridge & "Return by May 24" Guarantee
- **Target Audience:** 55+ RV resorts, Good Sam / Escapees / FMCA chapters, and seasonal snowbird clubs in northern states and Florida winter parks.
- **Hook / Angle:** *"Loan your spare rig for 60–180 days with a written 'Return by May 24' Memorial Day guarantee—backed by a 15-point safety inspection and disaster insurance rider."* Snowbird owners who already own a second rig or park model can put an unused travel trailer to work for a vetted Brevard family.
- **Required Pre-Launch Gate:** `HOLD_FOR_MONDAY_GO_LIVE` (FL Counsel sign-off on exact early-recall notice days in `02_TRACK_B_BAILMENT_AGREEMENT_DRAFT.md` + Track B Insurance Rider).
- **Guardrails:** Zero Uncoordinated Deployment (ESF-15 / EmergencyRV matching only); Privacy Shield (no survivor names/addresses in club updates); written bailment + pre/post 15-point QA inspection mandatory.
- **Sample `squad_12` JSON Payload:**
```json
{
  "innovation_id": "INNOV-OUTREACH-02A",
  "proposal_type": "MEDIA_FORMAT_PITCH",
  "target_squad": "squad_03_pr_donor_relations",
  "proposal_details": {
    "channel": "Snowbird Clubs & 55+ Communities",
    "campaign_hook": "Snowbird-to-Survivor RV Bridge (Return by May 24 Guarantee)",
    "bailment_term_days": "60-180",
    "qa_standard": "15-point physical RV safety & HVAC inspection",
    "gate": "HOLD_FOR_MONDAY_GO_LIVE"
  },
  "expected_impact": "Unlocks high-reliability, well-maintained seasonal RVs from 55+ owners with clear return-by-Memorial-Day assurance."
}
```

### Idea 2B — Club Newsletter Blurb + "$1,250 Six-Tote Sponsor" Table Talk
- **Target Audience:** Snowbird park activity directors, HOA newsletters, and winter club coffee-hour coordinators.
- **Hook / Angle:** Short, ready-to-paste newsletter blurb pairing the RV loan story with an easy group action: *"Not loaning a rig? Pool $1,250 as a club to outfit one family's 6-Tote Move-In Kit (from Priority 1 Cleanup Tools to Tote 6 Power & Lighting)."*
- **Required Pre-Launch Gate:** `HOLD_FOR_MONDAY_GO_LIVE` (Fiscal Sponsorship + FDACS-10100 + Squad 06 fund segregation).
- **Guardrails:** Strict Do-Not-Donate List enforced if clubs collect physical items; Privacy Shield in all club-facing impact recaps.
- **Sample `squad_12` JSON Payload:**
```json
{
  "innovation_id": "INNOV-OUTREACH-02B",
  "proposal_type": "FUNDING_OPPORTUNITY",
  "target_squad": "squad_03_pr_donor_relations",
  "proposal_details": {
    "channel": "Snowbird Clubs & 55+ Communities",
    "deliverable": "Club Newsletter Blurb + $1,250 6-Tote Pool",
    "sms_cta": "SEND HELP to 727727",
    "gate": "HOLD_FOR_MONDAY_GO_LIVE"
  },
  "expected_impact": "Generates pooled $1,250 6-tote kit sponsorships and $250 fuel-tier gifts from seasonal communities."
}
```

---

## Channel 3: Faith-Based & Civic Groups (Churches, Rotary, Kiwanis, Lions, Elks)

### Idea 3A — "$1,250 Six-Tote Packing Party" in a Box
- **Target Audience:** Brevard & Central FL churches, Rotary, Kiwanis, Lions, and Elks lodges.
- **Hook / Angle:** Turn a Saturday morning fellowship hall into a precision disaster-supply assembly line. Each sponsored `$1,250` kit follows the exact **Squad 01** 6-tote manifest:
  - Priority 1 Cleanup Tools (`$240`)
  - Tote 1 Water & Hookup (`$180`)
  - Tote 2 Food & Kitchen (`$260`)
  - Tote 3 Bedding & Linens (`$220`)
  - Tote 4 Hygiene & First Aid (`$160`)
  - Tote 6 Power & Lighting (`$190`)
- **Required Pre-Launch Gate:** `HOLD_FOR_MONDAY_GO_LIVE` (Fiscal Sponsorship + FDACS-10100 + Staging Hub clearance at Tony Rosa Community Center, Veterans Memorial Complex, or Cocoa Relief Staging Depot).
- **Guardrails:** **Strict Do-Not-Donate Sorting Checklist** posted at every table (NO used clothing, NO loose bedding, NO used furniture, NO standard household TP, NO powder detergents, NO glass, NO opened/expired goods, NO bleach packed inside sealed buckets); Zero Uncoordinated Deployment (all packed totes go to staging hubs, never self-delivered to survivor homes).
- **Sample `squad_12` JSON Payload:**
```json
{
  "innovation_id": "INNOV-OUTREACH-03A",
  "proposal_type": "OPERATIONAL_OPTIMIZATION",
  "target_squad": "squad_01_logistics_supply_chain",
  "proposal_details": {
    "channel": "Faith-Based & Civic Groups",
    "unit_budget_usd": 1250.0,
    "tote_count": 6,
    "strict_guardrail": "Strict Do-Not-Donate Checklist & upright unsealed bleach rule",
    "staging_hubs": [
      "Tony Rosa Community Center (Palm Bay)",
      "Veterans Memorial Complex (West Melbourne)",
      "Cocoa Relief Staging Depot (Cocoa)"
    ],
    "gate": "HOLD_FOR_MONDAY_GO_LIVE"
  },
  "expected_impact": "Standardizes volunteer packing velocity and eliminates unusable donations at Brevard staging hubs."
}
```

### Idea 3B — Sunday / Club "$250 Fuel Tier" Adoption & 48-Hour GPS Stewardship Loop
- **Target Audience:** Civic club boards and faith-based benevolence committees.
- **Hook / Angle:** *"Adopt one haul for $250."* Within 48 hours of dispatch, **Squad 03** delivers a PII-scrubbed stewardship update matching the club's `$250` gift to a verified volunteer driver's GPS tow route and fuel manifest.
- **Required Pre-Launch Gate:** `HOLD_FOR_MONDAY_GO_LIVE` (Fiscal Sponsorship + FDACS-10100 + Squad 06 Volunteer Driver Relocation Fund active).
- **Guardrails:** Privacy Shield (route generalized to county/ZIP, zero survivor PII); 48-hour stewardship loop strictly restricted to verified dispatches.
- **Sample `squad_12` JSON Payload:**
```json
{
  "innovation_id": "INNOV-OUTREACH-03B",
  "proposal_type": "FUNDING_OPPORTUNITY",
  "target_squad": "squad_03_pr_donor_relations",
  "proposal_details": {
    "channel": "Faith-Based & Civic Groups",
    "donor_tier_usd": 250,
    "stewardship_window_hours": 48,
    "privacy_rule": "PII-scrubbed GPS tow route & fuel manifest only",
    "gate": "HOLD_FOR_MONDAY_GO_LIVE"
  },
  "expected_impact": "Provides tangible, high-trust 48-hour feedback loops that drive repeat civic club sponsorships."
}
```

---

## Channel 4: HVAC & Skilled Trades Associations

### Idea 4A — EPA 608 / Commercial Refrigeration "Portable Stabilization" Strike Team Roster
- **Target Audience:** Florida & national HVAC/refrigeration chapters, Universal EPA 608 technician networks, and trade alumni groups.
- **Hook / Angle:** Founded by a 15+ year commercial HVAC & industrial refrigeration lead, the initiative recruits credentialed techs to stage, test, and deploy **portable LGR dehumidifiers, spot coolers, and inverter generators**—plus conduct **15-point RV HVAC/electrical/LP checks** at staging hubs.
- **Required Pre-Launch Gate:** `HOLD_FOR_MONDAY_GO_LIVE` (Fiscal Sponsorship + Staging Hub clearance + Volunteer Waiver sign-off).
- **Guardrails:** **Phase 1 DBPR Licensing Boundary strictly enforced**—unlicensed staff/volunteers deploy portable stabilization gear only; **NO** permanent central HVAC work, **NO** breaker drops, and **NO** sewer taps unless performed by a **Florida DBPR Certified Class A/B** contractor. Zero Uncoordinated Deployment (ESF-15 / Squad 11 Score 4 routing only).
- **Sample `squad_12` JSON Payload:**
```json
{
  "innovation_id": "INNOV-OUTREACH-04A",
  "proposal_type": "COMMUNITY_IDEA_EVALUATION",
  "target_squad": "squad_10_quality_assurance",
  "proposal_details": {
    "channel": "HVAC & Skilled Trades Associations",
    "credentials_targeted": ["EPA_608_UNIVERSAL", "DBPR_CLASS_A_B_FOR_PERM_WORK"],
    "phase_1_scope": "Portable LGR dehumidifiers, spot coolers, generators, 15-point RV QA",
    "dbpr_boundary": "No permanent central HVAC, breaker drops, or sewer taps without DBPR Class A/B",
    "gate": "HOLD_FOR_MONDAY_GO_LIVE"
  },
  "expected_impact": "Accelerates 15-point RV HVAC checks (delta-T >= 15F) and Score 4 mold-risk portable dehumidifier staging."
}
```

### Idea 4B — "Branch 2 Energy Equity" Dual-Track Trade Pipeline Preview
- **Target Audience:** Licensed Florida DBPR Class A/B HVAC contractors and trade association boards.
- **Hook / Angle:** Introduce the **Dual-Branch Mission**: immediate Phase 1 portable flood stabilization today, transitioning into **Branch 2 (Permanent National Energy Equity)**—year-round mini-split and heat pump installations aligned with **HHS LIHEAP** and **DOE WAP** (executed strictly by DBPR-licensed contractors).
- **Required Pre-Launch Gate:** `HOLD_FOR_MONDAY_GO_LIVE` (Entity separation between 501(c)(3) Foundation and for-profit contracting verified by Squad 07).
- **Guardrails:** Strict entity separation (`501(c)(3)` vs for-profit LLC pursuing NAICS `238220`/`811310`); DBPR Class A/B boundary; zero implied contract commitments before Monday go-live.
- **Sample `squad_12` JSON Payload:**
```json
{
  "innovation_id": "INNOV-OUTREACH-04B",
  "proposal_type": "FUNDING_OPPORTUNITY",
  "target_squad": "squad_07_legal_compliance_data_security",
  "proposal_details": {
    "channel": "HVAC & Skilled Trades Associations",
    "branch": "branch_2_permanent_energy_equity",
    "programs": ["HHS LIHEAP", "DOE WAP"],
    "licensing": "Florida DBPR Certified Class A/B required",
    "gate": "HOLD_FOR_MONDAY_GO_LIVE"
  },
  "expected_impact": "Builds a vetted roster of DBPR-licensed contractors for Phase 2/Branch 2 transition without violating Phase 1 boundaries."
}
```

---

## Channel 5: Restaurant & Bar Cold-Chain Partnerships

### Idea 5A — `COMMERCIAL_KITCHEN_BAR` Video Triage + Portable Cold-Chain Rescue
- **Target Audience:** Independent restaurants, bars, and neighborhood food hubs across the 12/13-county flood zone.
- **Hook / Angle:** *"Submerged walk-in cooler or downed ice machine? Upload a 30-second video for Score 3 Cold-Chain Triage."* **Squad 11** (`squad_11_citizen_telemetry_video_intake`) scores `COMMERCIAL_KITCHEN_BAR` submissions at **Urgency Score 3** to route portable cold-chain support (Cooper & Hunter / Whynter portable cold-chain units, inverter generators, and `$3,500` Mobile Cold-Chain Triage Kits).
- **Required Pre-Launch Gate:** `HOLD_FOR_MONDAY_GO_LIVE` (Fiscal Sponsorship + Cooper & Hunter Doral clearinghouse pitch activated + DBPR boundary enforced).
- **Guardrails:** Phase 1 DBPR Licensing Boundary (portable equipment & triage only unless DBPR-licensed/for-profit commercial refrigeration entity); Zero Uncoordinated Deployment; Privacy Shield on uploaded kitchen telemetry.
- **Sample `squad_12` JSON Payload:**
```json
{
  "innovation_id": "INNOV-OUTREACH-05A",
  "proposal_type": "OPERATIONAL_OPTIMIZATION",
  "target_squad": "squad_11_citizen_telemetry_video_intake",
  "proposal_details": {
    "channel": "Restaurant & Bar Cold-Chain Partnerships",
    "submitter_type": "COMMERCIAL_KITCHEN_BAR",
    "urgency_score": 3,
    "hardware_focus": ["Cooper & Hunter", "Whynter portable cold-chain", "$3,500 Mobile Cold-Chain Triage Kit"],
    "gate": "HOLD_FOR_MONDAY_GO_LIVE"
  },
  "expected_impact": "Preserves local food-hub cold chains and links $3,500 donor tier stewardship directly to active commercial triage."
}
```

### Idea 5B — Counter QR / `SEND HELP` to `727727` + CCV Round-Up Readiness
- **Target Audience:** High-foot-traffic Brevard restaurants, coffee shops, and bars that want to support flood relief at the counter.
- **Hook / Angle:** Place a clean light-palette counter/window flyer (`#0B192C`, `#FF6B00`, `#F4F7FE`) featuring `Text SEND HELP to 727727` (3 SMS flows: Shelter/Intake, Volunteer, 1-Click Donate + Double the Donation) and optional POS round-up/match once **FL CCV (`Fla. Stat. § 496.414`)** written consent is signed.
- **Required Pre-Launch Gate:** `HOLD_FOR_MONDAY_GO_LIVE` (Fiscal Sponsorship + FDACS-10100 + Written FL CCV Consent executed before any POS round-up or public QR solicitation).
- **Guardrails:** FDACS-10100 & `Fla. Stat. § 496.414` (written CCV consent + 3-year accounting); Privacy Shield; no live SMS or payment links until Monday switch flips.
- **Sample `squad_12` JSON Payload:**
```json
{
  "innovation_id": "INNOV-OUTREACH-05B",
  "proposal_type": "COMMUNITY_IDEA_EVALUATION",
  "target_squad": "squad_13_merch_mobile_engagement",
  "proposal_details": {
    "channel": "Restaurant & Bar Cold-Chain Partnerships",
    "sms_shortcode": "SEND HELP to 727727",
    "ccv_statute": "Fla. Stat. 496.414",
    "fdacs_requirement": "FDACS-10100 active + written CCV consent",
    "gate": "HOLD_FOR_MONDAY_GO_LIVE"
  },
  "expected_impact": "Turns partner restaurants into zero-overhead micro-donation and volunteer intake hubs post-Monday go-live."
}
```

---

## Channel 6: College, Engineering & Community Volunteer Drives (Brevard / Central FL)

### Idea 6A — Campus "6-Tote Assembly & GIS/PII-Scrubbing" Sprint
- **Target Audience:** Brevard & Central FL college engineering clubs, student government associations, and community service orgs.
- **Hook / Angle:** Pair hands-on logistics with digital relief ops: students can either (1) assemble `$1,250` 6-tote kits under the **Strict Do-Not-Donate** protocol, or (2) staff **Squad 05 / Squad 11** digital shifts scrubbing PII from crowdsourced flood videos and tagging generalized ZIP/neighborhood GIS markers.
- **Required Pre-Launch Gate:** `HOLD_FOR_MONDAY_GO_LIVE` (Staging Hub clearance + Volunteer Waiver sign-off + Privacy Shield SOP).
- **Guardrails:** Privacy Shield (strict zero-PII handling training before touching any video/GIS data); Strict Do-Not-Donate checklist; Zero Uncoordinated Deployment (no student self-deployment to flood zones).
- **Sample `squad_12` JSON Payload:**
```json
{
  "innovation_id": "INNOV-OUTREACH-06A",
  "proposal_type": "COMMUNITY_IDEA_EVALUATION",
  "target_squad": "squad_11_citizen_telemetry_video_intake",
  "proposal_details": {
    "channel": "College, Engineering & Community Volunteer Drives",
    "region": "Brevard / Central FL",
    "tracks": ["6-Tote Assembly", "PII-Scrubbing & ZIP-Level GIS Tagging"],
    "guardrails": ["Privacy Shield", "Zero Uncoordinated Deployment", "Strict Do-Not-Donate"],
    "gate": "HOLD_FOR_MONDAY_GO_LIVE"
  },
  "expected_impact": "Increases tote-packing throughput ahead of Dec 12-13 Phase 4 staging and speeds up PII-safe Squad 11 telemetry triage."
}
```

### Idea 6B — Tow-Driver & Fleet Support Recruitment ("Haul Hope to Brevard")
- **Target Audience:** Local truck-owner communities, off-road/towing clubs, and community volunteers with 3/4-ton or 1-ton tow vehicles.
- **Hook / Angle:** Recruit credentialed volunteer tow drivers for **Squad 01** (`06_VOLUNTEER_TOW_DRIVER_ONBOARDING_AND_DISPATCH_DRAFT.md`), backed by **Squad 06** IRS Accountable Plan compliance (`$0.14/mile` charitable deduction vs. 100% receipt-backed actual reimbursement, `$166/night` GSA Brevard lodging cap) and **Squad 13** fleet magnets.
- **Required Pre-Launch Gate:** `HOLD_FOR_MONDAY_GO_LIVE` (Track B Insurance Rider + Fiscal Sponsorship + Driver Onboarding & Waiver active).
- **Guardrails:** Zero Uncoordinated Deployment (no tow without Squad 01 `CLEARED_FOR_TOW` + Squad 10 15-point `PASSED_CLEARED_FOR_OCCUPANCY` + ESF-15 referral ID); IRS Accountable Plan documentation mandatory.
- **Sample `squad_12` JSON Payload:**
```json
{
  "innovation_id": "INNOV-OUTREACH-06B",
  "proposal_type": "OPERATIONAL_OPTIMIZATION",
  "target_squad": "squad_01_logistics_supply_chain",
  "proposal_details": {
    "channel": "College, Engineering & Community Volunteer Drives",
    "role": "Volunteer Tow Driver Onboarding",
    "financial_rules": {
      "irs_mileage_rate": 0.14,
      "gsa_brevard_lodging_cap": 166.0,
      "reimbursement_standard": "IRS Pub 463 & Pub 3833 Accountable Plan"
    },
    "gate": "HOLD_FOR_MONDAY_GO_LIVE"
  },
  "expected_impact": "Builds a vetted, insured tow-driver bench ready for Dec 14 Wave 1 RV deployment."
}
```
