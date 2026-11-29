# [DRAFT — HOLD_FOR_MONDAY_GO_LIVE — ALIGNED WITH DAY_1_STEP_BY_STEP_ACTION_PLAN.md] All-Squad Day-1 Readiness Pack

> **Status:** `[DRAFT — HOLD_FOR_MONDAY_GO_LIVE — ALIGNED WITH DAY_1_STEP_BY_STEP_ACTION_PLAN.md]`  
> **Scope:** Concise, actionable Day-1 operational readiness briefs for the **7 squads not covered by a dedicated playbook in `03_SQUAD_PLAYBOOKS/`** (`squad_01`, `squad_06`, `squad_07`, `squad_09`, `squad_10`, `squad_11`, `squad_12`).  
> **Aligned Command Docs:**
> - `/home/antigravity/operations/00_COMMAND_CENTER/DAY_1_STEP_BY_STEP_ACTION_PLAN.md` (Steps 1–4)
> - `/home/antigravity/operations/00_COMMAND_CENTER/MONDAY_GO_LIVE_LAUNCH_SWITCH.md` (Gate 0 & Steps 1–5)
> - `/home/antigravity/upload/antigravity-master-manifest.json` (`v2.4.0`)

---

## Cross-Squad Reconciliation Notes (Read Before Executing)

1. **12 vs. 13 Declared Counties (Osceola):**
   - `antigravity-master-manifest.json` (`operational_scope.declared_disaster_zones`) enumerates **12** counties: `Brevard`, `Indian River`, `St. Johns`, `Volusia`, `Palm Beach`, `Flagler`, `Orange`, `Putnam`, `Seminole`, `Martin`, `Okeechobee`, `Miami-Dade`.
   - `DAY_1_STEP_BY_STEP_ACTION_PLAN.md` and `MONDAY_GO_LIVE_LAUNCH_SWITCH.md` (IRS Pub 3833 regional recovery footprint) list **13** counties, adding **Osceola** (5 Primary/Staging: Brevard, Volusia, Indian River, St. Johns, Palm Beach; 8 Regional Recovery: Flagler, Orange, Seminole, Putnam, Osceola, Martin, Okeechobee, Miami-Dade).
   - **Operational Rule:** Use the 12-county manifest list for strict schema/GIS validation, and include **Osceola** in IRS Pub 3833 sponsorship narratives as documented in Step 1 of `DAY_1_STEP_BY_STEP_ACTION_PLAN.md`.
2. **15-Point vs. 18-Point QA Inspection Form:**
   - `antigravity-master-manifest.json` (`squad_10_quality_assurance.operational_rules.physical_15_point_checklist`) and `01_RV_INTAKE_ORDER_PACKET/03_15_POINT_QA_INSPECTION_FORM.md` define the canonical **15-point** physical RV safety & HVAC inspection checklist.
   - The `disaster_reactors` web dashboard UI labels its extended inspection tracker `18-Point RV QA` (wired to `/api/inspections`), and `DRAFT_SQUAD_04_WINTER_STORAGE_HACK_CAMPAIGN.md` uses the canonical **15-point** RV QA inspection checklist.
   - **Operational Rule:** Field release clearance requires passing all **15 canonical points** in `physical_15_point_checklist`.
3. **Tote 5 / Tote 6 Numbering (`$1,250` Six-Tote Manifest):**
   - In `antigravity-master-manifest.json` (`squad_01_logistics_supply_chain.operational_rules.six_tote_manifest`), the 6 totes are keyed as:
     - `priority_1_cleanup_tools` (`$240.00` — referenced by `squad_11` as **"Tote 5 cleanup gear"**)
     - `tote_1_water_hookup` (`$180.00`)
     - `tote_2_food_kitchen` (`$260.00`)
     - `tote_3_bedding_linens` (`$220.00`)
     - `tote_4_hygiene_first_aid` (`$160.00`)
     - `tote_6_power_lighting` (`$190.00`)
   - Total = **`$1,250.00`** (`SIX_TOTE_UNIT_BUDGET`), with `priority_1_cleanup_tools` occupying the Tote 5 slot in physical packing sequence.

---

## 1. `squad_01_logistics_supply_chain` — Logistics & Supply Chain Squad

### (a) Mission & Exact Manifest Constants
- **Two-Track RV Fleet:**
  - `TRACK_A_DONATION`: Outright 501(c)(3) donation via **EmergencyRV** for permanent fleet housing or total-loss survivor placements (6–18 months).
  - `TRACK_B_LOAN`: 60–180 day fixed-term owner loan backed by written bailment agreement and disaster insurance rider.
- **Six-Tote Unit Budget (`SIX_TOTE_UNIT_BUDGET`):** **`$1,250.00`** total (`priority_1_cleanup_tools` `$240`, `tote_1_water_hookup` `$180`, `tote_2_food_kitchen` `$260`, `tote_3_bedding_linens` `$220`, `tote_4_hygiene_first_aid` `$160`, `tote_6_power_lighting` `$190`), plus Vulnerable Add-On Kits (Senior Care Kit, Infant/Child Kit).
- **Strict Do-Not-Donate Guardrails:** NO used clothing, NO loose bedding, NO used furniture, NO standard household toilet paper, NO powder detergents, NO glass containers, NO opened/expired goods, NO bleach packed inside sealed buckets (concentrated unscented bleach travels upright, NEVER sealed inside bucket).
- **Staging Hubs (`PRIMARY_STAGING_HUBS`):**
  1. `Tony Rosa Community Center (Palm Bay, FL)`
  2. `Veterans Memorial Complex (West Melbourne, FL)`
  3. `Cocoa Relief Staging Depot (Cocoa, FL)`

### (b) Day-1 Actions (Aligned to `DAY_1_STEP_BY_STEP_ACTION_PLAN.md` Steps 1–4 & Launch Switch Step 4)
1. **Step 2 (ESF-15 / EmergencyRV Referral Linkages):** Stand up the referral-matching intake queue with **United Way Space Coast (ESF 15)** and **EmergencyRV**; enforce **Zero Uncoordinated Deployment** (zero RVs or drivers dispatched without a verified referral ID).
2. **Step 3 (Staging Hub Clearance):** Support Founder requests for temporary staging clearance and 30A/50A power pedestal + water/sewer verification at **Tony Rosa Community Center**, **Veterans Memorial Complex**, and **Cocoa Relief Staging Depot**.
3. **Pre-Stage Tow & Tote Templates:** Verify `01_RV_OWNER_INTAKE_AND_ORDER_SOP.md`, `04_SIX_TOTE_1250_PACKING_MANIFEST.md`, and `06_VOLUNTEER_TOW_DRIVER_ONBOARDING_AND_DISPATCH_DRAFT.md` are ready for Phase 2 (Dec 1–3) activation and Phase 4 (Dec 12–13) tote packing.

### (c) `HOLD_FOR_MONDAY_GO_LIVE` Blockers / Gate 0 Dependencies
- **Blocked until Gate 0:** No Track A/B RV intake commitments, no Cooper & Hunter Doral dock-to-truck pickup (`3550 NW 113th Ct, Doral, FL 33178`), and no tow dispatches until **Fiscal Sponsorship Active**, **Track B Disaster Insurance Rider Active**, and **FL Counsel Sign-Off** on `02_TRACK_B_BAILMENT_AGREEMENT_DRAFT.md` and `05_SURVIVOR_OCCUPANCY_LICENSE_DRAFT.md`.

### (d) Required Output Schema Fields (`antigravity-master-manifest.json`)
- **Required:** `manifest_id`, `unit_id`, `track_type` (`TRACK_A_DONATION` | `TRACK_B_LOAN`), `trailer_specs` (`year_make_model`, `gvwr_lbs`, `hitch_weight_lbs`, `hookup_verified`), `tote_inventory_status`, `assigned_driver_id`, `delivery_clearance` (`CLEARED_FOR_TOW` | `HOLD_INSPECTION_PENDING`).
- **Optional:** `staging_hub`.

### (e) Reconciliation Notes
- Track the Tote 5 (`priority_1_cleanup_tools`, `$240`) / Tote 6 (`tote_6_power_lighting`, `$190`) key naming across `disaster_reactors.db` pack manifests so `$1,250` totals reconcile cleanly.

---

## 2. `squad_06_financial_management` — Financial Management & Accounting Squad

### (a) Mission & Exact Manifest Constants
- **Lead Mandate:** Audit restricted relocation funds, enforce IRS Accountable Plan driver reimbursements, and process donor gift matching.
- **Restricted Fund Segregation:**
  1. `Volunteer Driver Relocation Fund (restricted)`
  2. `Hardware Procurement Fund (restricted)`
  3. `General Relief Operating Fund`
- **Accountable Plan Rules (IRS Pub 463 & Pub 3833):**
  - Requires verified haul dispatch, itemized fuel receipts, electronic toll records, odometer logs.
  - **GSA FY 2026 Brevard Lodging Cap (`GSA_FY2026_LODGING_CAP_BREVARD`):** **`$166.00/night`**.
  - **IRS Volunteer Mileage Rate (`IRS_VOLUNTEER_MILEAGE_RATE`):** **`$0.14/mile`** charitable deduction vs. 100% receipt-backed actual reimbursement.
  - Mandatory reconciliation and return of excess travel advances.
- **Crowdfunding Tiers:** `$250` (Driver Fuel & Tolls), `$1,500` (Commercial LGR Dehumidifier), `$3,500` (Mobile Cold-Chain Triage Kit).

### (b) Day-1 Actions (Aligned to `DAY_1_STEP_BY_STEP_ACTION_PLAN.md` Step 1 & Launch Switch Step 3)
1. **Step 1 (Fiscal Sponsorship Intake):** Prepare restricted-fund ledger structure for fast-start Fiscal Sponsor onboarding (**The Relief Foundation**, **Givinga Foundation**, or **Fiscal Sponsorship Allies**) covering the IRS Pub 3833 footprint.
2. **Pre-Configure 3-Fund Chart of Accounts:** Segregate `Volunteer Driver Relocation Fund`, `Hardware Procurement Fund`, and `General Relief Operating Fund` before the first dollar lands (Launch Switch Step 3.1).
3. **Accountable Plan Template Readiness:** Stage driver reimbursement packet enforcing `$166/night` Brevard lodging cap, `$0.14/mi` vs. receipt-backed rules, and excess-advance clawback.

### (c) `HOLD_FOR_MONDAY_GO_LIVE` Blockers / Gate 0 Dependencies
- **Blocked until Gate 0:** Zero live donation processing, zero Double the Donation live checkout, and zero travel advances issued until **Fiscal Sponsorship Active** + **FDACS-10100** confirmation.

### (d) Required Output Schema Fields (`antigravity-master-manifest.json`)
- **Required:** `transaction_id`, `fund_category`, `revenue_source`, `disbursement_details` (`driver_id`, `verified_fuel_receipts`, `verified_lodging_cost`, `lodging_cap_compliant`, `advance_issued`, `net_reimbursement_payable`, `excess_due_back`), `audit_status`.

### (e) Reconciliation Notes
- Ensure donor receipts/acknowledgments cite the active Fiscal Sponsor's 501(c)(3) EIN and IRS Pub 3833 Indefinite Charitable Class across the 13-county footprint (including Osceola) while `FL_SUNBIZ_STATUS` (`PENDING_FILE_70`), `IRS_FORM_1023_TYPE` (`FULL_1023_600_FEE`), and `FL_SALES_TAX_EXEMPTION` (`FL_FORM_DR5_PENDING_APPROVAL`) progress in parallel.

---

## 3. `squad_07_legal_compliance_data_security` — Legal Compliance, Regulatory & Data Security Squad

### (a) Mission & Exact Manifest Constants
- **Lead Mandate:** Enforce 501(c)(3) rules, FDACS-10100 filings, RV bailments, DBPR trade licensing boundaries, and survivor data privacy.
- **Fast-Start Sponsorship & Filings:**
  - 3–7 day Fiscal Sponsorship via **The Relief Foundation**, **Givinga Foundation**, or **Fiscal Sponsorship Allies**.
  - **FL Sunbiz Non-Profit Corporation:** `$70` fee, 3+ unrelated board directors (`PENDING_FILE_70`); reasonable compensation rule (founder recusal from salary vote, documented in board minutes).
  - **IRS Form 1023:** Full Form 1023 (`$600` fee via Pay.gov), bypassing `$50,000` cap of 1023-EZ.
  - **State Filings:** `FDACS-10100` (Chapter 496 F.S.), Charleston Principles for digital crowdfunding, Florida Form DR-5 sales tax exemption (Form DR-14).
  - **Entity Separation:** Strict separation between 501(c)(3) Foundation and for-profit LLC pursuing SAM.gov / FEMA Region 4 contracting (NAICS `238220`/`811310`).
- **Phase 1 DBPR Licensing Boundary:** Restrict unlicensed staff/volunteers strictly to portable stabilization gear (portable LGR dehumidifiers, spot coolers, generators). Forbid permanent central HVAC work, breaker drops, or sewer taps without **Florida DBPR Certified Class A/B** licensing.

### (b) Day-1 Actions (Aligned to `DAY_1_STEP_BY_STEP_ACTION_PLAN.md` Steps 1 & 4)
1. **Step 1 (Fiscal Sponsorship & Sunbiz):** Support Founder's Day-1 application to fast-start Fiscal Sponsors and prepare the `$70` FL Sunbiz Non-Profit filing package (3+ unrelated directors).
2. **Step 4 (Florida Legal Counsel Review Package):** Transmit `01_RV_INTAKE_ORDER_PACKET/02_TRACK_B_BAILMENT_AGREEMENT_DRAFT.md` and `05_SURVIVOR_OCCUPANCY_LICENSE_DRAFT.md` to Florida legal counsel to:
   - Confirm the Occupancy License is an enforceable **revocable license** (not a Florida Chapter 83 residential lease).
   - Fill in the exact early-recall notice period (`____ days`) in the Track B Bailment Agreement.
   - Verify Liability Release & Property Owner Consent language under Florida law.
3. **Privacy Shield & CCV Pre-Check:** Audit all draft outreach/websites for zero survivor PII and stage written FL CCV consent (`Fla. Stat. § 496.414`) for any future business round-up partnerships.

### (c) `HOLD_FOR_MONDAY_GO_LIVE` Blockers / Gate 0 Dependencies
- **Squad 07 IS Gate 0:** Nothing flips to `ACTIVE_GO_LIVE` until Squad 07 verifies all three Gate 0 confirmations: (1) Fiscal Sponsorship + FDACS-10100 active, (2) Track B Disaster Insurance Rider binder received, and (3) FL Counsel sign-off on Track B Bailment & Survivor Occupancy License.

### (d) Required Output Schema Fields (`antigravity-master-manifest.json`)
- **Required:** `compliance_audit_id`, `audit_target`, `status`, `findings`, `risk_mitigation_action`, `sign_off_granted` (boolean).
- **Optional:** `statutory_references` (array of strings).

### (e) Reconciliation Notes
- Reconcile `antigravity-master-manifest.json` `global_environmental_variables` (`FISCAL_SPONSOR_STATUS: ACTIVE`, `FDACS_REGISTRATION: FDACS_10100_ACTIVE`) with live pre-launch reality (`HOLD_FOR_MONDAY_GO_LIVE` until Monday confirmation is physically verified by Robert Davis).

---

## 4. `squad_09_project_management_unit` — Project Management Unit (PMU) Squad

### (a) Mission & Exact Manifest Constants
- **Lead Mandate:** Enforce the **17-Day Rapid-Deployment Timeline (Target Launch Dec 14, 2026)** and monitor 90-day institutional roadmap gates.
- **Timeline Phases:**
  - `phase_1_nov_28_30`: Fiscal & partner alignment (Sunbiz incorporation, fiscal sponsorship, FDACS, SAM.gov, Cooper & Hunter pitch).
  - `phase_2_dec_1_3`: Intake, drivers & logistics (two-track RV form, driver onboarding, fuel/lodging partners).
  - `phase_3_dec_4_8`: Supply hub & 15-point inspections (central drop-off, unit inspection, recipient matching) with 3-day buffer Dec 9–11.
  - `phase_4_dec_12_13`: Tote packing drive & dispatch staging (volunteer 6-tote packing, driver route packets).
  - `phase_5_dec_14`: **Target Launch Date — Wave 1 RV Deployment** (tow dispatch, on-site setup, hookups, family move-in).
  - `phase_6_dec_21`: Wave 2 Scaling & expense reconciliation (IRS Accountable Plan audit, hub restock).

### (b) Day-1 Actions (Aligned to `DAY_1_STEP_BY_STEP_ACTION_PLAN.md` Steps 1–4 & Launch Switch Step 5)
1. **Track Phase 1 (`Nov 28–30`) Critical Path:** Log completion status of Day-1 Steps 1–4 (Fiscal Sponsorship inquiry, ESF-15/EmergencyRV linkage, 3 Staging Hub clearance requests, FL Counsel review submission) in `00_COMMAND_CENTER/17_DAY_DEPLOYMENT_TRACKER.md`.
2. **Prepare Monday Switch Sync:** Pre-stage the `MONDAY_GO_LIVE_LAUNCH_SWITCH.md` Step 5 checklist to transition Phase 1 -> Phase 2 (`Dec 1–3`) and update `disaster_reactors.db` (`suggestions` table) from `HOLD_FOR_MONDAY_GO_LIVE` to `ACTIVE_GO_LIVE`.

### (c) `HOLD_FOR_MONDAY_GO_LIVE` Blockers / Gate 0 Dependencies
- **Blocked until Gate 0:** Phase 2 (`Dec 1–3`) external intake/outreach cannot transition to `ACTIVE` until Gate 0 (Fiscal Sponsorship + Track B Insurance Rider + FL Counsel Sign-Off) clears on Monday, Nov 30, 2026.

### (d) Required Output Schema Fields (`antigravity-master-manifest.json`)
- **Required:** `pmu_log_id`, `active_phase`, `target_launch_date`, `critical_path_status`, `milestone_completion_pct`.
- **Optional:** `blocker_details` (object).

### (e) Reconciliation Notes
- Maintain strict alignment between `17_DAY_DEPLOYMENT_TRACKER.md`, `DAY_1_STEP_BY_STEP_ACTION_PLAN.md`, and `disaster_reactors.db` `suggestions` status flags.

---

## 5. `squad_10_quality_assurance` — Quality Assurance (QA) Squad

### (a) Mission & Exact Manifest Constants
- **Lead Mandate:** Conduct **15-point physical RV safety and HVAC inspections**, verify on-site hookups, and audit inter-agent JSON schemas.
- **Canonical 15-Point Physical Checklist:**
  1. Tires (DOT < 5 yrs, no dry-rot, cold PSI)
  2. Hitch & Coupler (latch, chains, breakaway, 7-pin)
  3. Running Gear (bearings greased, electric drum brakes)
  4. Roof & Sealing (lap sealant, slide-out seals, zero ingress)
  5. Shore Power Electrical (30A/50A breaker, polarity, converter 13.6–14.4V DC)
  6. Outlets & GFCI (kitchen, bath, exterior trip test)
  7. Battery Health (12V deep-cycle >= 12.4V resting)
  8. LP Gas System (manometer pressure decay zero leaks, regulator, tanks in date)
  9. HVAC / Climate Control (roof A/C or mini-split rated amps, clean coils, delta-T >= 15°F)
  10. Fresh Water System (PEX 40 PSI, pump cycles off, water heater flushed)
  11. Waste Holding Tanks (black/gray valves smooth, no weeping, sewer collar intact)
  12. Life Safety Detectors (fresh 9V in smoke, CO, LP)
  13. Fire Extinguisher (2.5 lb ABC mounted, green zone)
  14. Emergency Egress (window latches & screens release freely)
  15. Leveling & Stability (stabilizer jacks lubricated, wood blocking pads staged)
- **On-Site Hookup Audit:** Confirm 30A/50A dedicated circuit, potable water bib, and legal sewer/septic dump point before unit arrival.

### (b) Day-1 Actions (Aligned to `DAY_1_STEP_BY_STEP_ACTION_PLAN.md` Step 3 & Launch Switch Step 4)
1. **Step 3 (Staging Hub Hookup Readiness):** Prepare on-site 30A/50A power pedestal and water/sewer verification checklist for **Tony Rosa Community Center**, **Veterans Memorial Complex**, and **Cocoa Relief Staging Depot**.
2. **Pre-Stage QA Forms & Schema Validation:** Verify `01_RV_INTAKE_ORDER_PACKET/03_15_POINT_QA_INSPECTION_FORM.md` is synced with `squad_10` JSON schema (`PASSED_CLEARED_FOR_OCCUPANCY` | `FAILED_REPAIRS_REQUIRED`) and audit all M1–M5 draft JSON payloads against `antigravity-master-manifest.json`.

### (c) `HOLD_FOR_MONDAY_GO_LIVE` Blockers / Gate 0 Dependencies
- **Blocked until Gate 0:** Physical staging-hub inspections and RV release certifications (`PASSED_CLEARED_FOR_OCCUPANCY`) cannot release units for occupancy until Gate 0 + Staging Hub MOUs are active.

### (d) Required Output Schema Fields (`antigravity-master-manifest.json`)
- **Required:** `inspection_cert_id`, `unit_id`, `inspection_type`, `checklist_results`, `overall_verdict` (`PASSED_CLEARED_FOR_OCCUPANCY` | `FAILED_REPAIRS_REQUIRED`), `certified_by`.
- **Optional:** `failed_items` (array of strings).

### (e) Reconciliation Notes
- **15-Point vs. 18-Point:** Canonical physical release is the **15-point** manifest checklist (`03_15_POINT_QA_INSPECTION_FORM.md`); the `disaster_reactors` dashboard `18-Point RV QA` view adds extended dashboard tracking fields without altering the 15-point pass/fail gate.

---

## 6. `squad_11_citizen_telemetry_video_intake` — Citizen Telemetry & Video Intake Intelligence Squad

### (a) Mission & Exact Manifest Constants
- **Lead Mandate:** Ingest, catalog, and analyze crowdsourced damage videos from homeowners, commercial kitchens, and community observers, scoring urgency.
- **Submitter Categories (`submitter_type`):**
  - `HOMEOWNER` (Displaced Homeowners: interior/exterior waterlines, structural drywall damage, yard space)
  - `COMMERCIAL_KITCHEN_BAR` (Restaurants, Bars & Food Hubs: submerged walk-in coolers, ice machines, food distribution assets)
  - `COMMUNITY_OBSERVER` (Onlookers & Community Observers: neighborhood flood levels, street access, watershed telemetry)
- **Urgency Scoring Matrix (`urgency_score` 1–5):**
  - `Score 5` (Critical Displacement): Home uninhabitable; family on-site; verified hookups -> Routes immediately to Logistics (`squad_01`).
  - `Score 4` (Active Flood / Mold Risk): Structure standing but saturated -> Routes to Logistics for LGR dehumidifiers and Tote 5 cleanup gear (`priority_1_cleanup_tools`).
  - `Score 3` (Commercial Kitchen Down): Food relief / cold-chain failure -> Routes to B2B/Technical Ops for generator / refrigeration repair.
  - `Score 1–2` (General Telemetry): Passed to PR (`squad_03`) and Social Media (`squad_04`) for verified storytelling after PII scrubbing.

### (b) Day-1 Actions (Aligned to `DAY_1_STEP_BY_STEP_ACTION_PLAN.md` Step 2 & Launch Switch Step 4)
1. **Step 2 (ESF-15 Alignment):** Align Score 5 / Score 4 intake triage queue with **United Way Space Coast (ESF 15)** and **EmergencyRV** referral IDs so **Zero Uncoordinated Deployment** is enforced from the first video upload.
2. **Privacy Shield & DB Verification:** Verify `disaster_reactors.db` `/api/intake` pipeline strips/masks residential PII before any Score 1–2 telemetry is passed to Squads 03/04, and confirm Score 4 routing tags `priority_1_cleanup_tools` (Tote 5) + Cooper & Hunter LGR dehumidifiers.

### (c) `HOLD_FOR_MONDAY_GO_LIVE` Blockers / Gate 0 Dependencies
- **Blocked until Gate 0:** No public video-intake campaign solicitation (`SEND HELP` to `727727`) and no live equipment dispatch from Score 3/4/5 tickets until **Fiscal Sponsorship**, **FDACS-10100**, and **ESF-15 referral matching** are active.

### (d) Required Output Schema Fields (`antigravity-master-manifest.json`)
- **Required:** `telemetry_id`, `submitter_type` (`HOMEOWNER` | `COMMERCIAL_KITCHEN_BAR` | `COMMUNITY_OBSERVER`), `urgency_score` (integer `1..5`), `extracted_damage_data` (`estimated_waterline_inches`, `mold_risk_level`, `commercial_equipment_identified`, `utility_status`), `routing_recommendation`.

### (e) Reconciliation Notes
- `squad_11` references **"Tote 5 cleanup gear"** for Score 4 mold-risk dispatches, which maps directly to `priority_1_cleanup_tools` (`$240`) in `squad_01`'s 6-tote manifest.

---

## 7. `squad_12_innovation_cross_squad_lab` — Innovation, Strategy & Continuous Optimization Squad

### (a) Mission & Exact Manifest Constants
- **Lead Mandate:** Operate as cross-squad R&D lab, analyzing community suggestions, synthesizing new media formats, and identifying emerging funding.
- **4 Core Channels (`proposal_type`):**
  - `COMMUNITY_IDEA_EVALUATION`: Filter, cluster, and evaluate community submissions from public web board; route actionable ideas to relevant squad leads.
  - `MEDIA_FORMAT_PITCH`: Develop novel storytelling hooks and documentary concepts; present to Squad 4 (Social Media).
  - `FUNDING_OPPORTUNITY`: Monitor state recovery allocations and corporate CSR programs; present to Squad 8 (Grant Writing).
  - `OPERATIONAL_OPTIMIZATION`: Analyze driver turnaround, 15-point check failures, and tote-packing velocities to push optimizations to Central Coordinator Hub.

### (b) Day-1 Actions (Aligned to `DAY_1_STEP_BY_STEP_ACTION_PLAN.md` Steps 1–4)
1. **Stage Creative Outreach Bank for Founder Review:** Compile `03_CREATIVE_OUTREACH_IDEA_BANK.md` across all 6 outreach channels with valid `squad_12` JSON payloads for Robert Davis's pre-launch review.
2. **Sync `disaster_reactors.db` Suggestions:** Ensure open suggestions in `/api/suggestions` (e.g., Suggestion #1 Palm Bay/West Melbourne 30A/50A hookups, Suggestion #2 Cooper & Hunter Doral LGR dehumidifier routing for Score 4 homes) remain tagged `HOLD_FOR_MONDAY_GO_LIVE` until Gate 0 clears.

### (c) `HOLD_FOR_MONDAY_GO_LIVE` Blockers / Gate 0 Dependencies
- **Blocked until Gate 0:** All external community outreach ideas, media pitches, and partner offers remain `[DRAFT — HOLD_FOR_MONDAY_GO_LIVE]` until Founder sign-off and Gate 0 confirmations.

### (d) Required Output Schema Fields (`antigravity-master-manifest.json`)
- **Required:** `innovation_id`, `proposal_type` (`COMMUNITY_IDEA_EVALUATION` | `MEDIA_FORMAT_PITCH` | `FUNDING_OPPORTUNITY` | `OPERATIONAL_OPTIMIZATION`), `target_squad`, `proposal_details` (object), `expected_impact` (string).

### (e) Reconciliation Notes
- All `squad_12` retrospectives and operational optimizations must reference the canonical **15-point** QA checklist and **6-tote `$1,250`** manifest.
