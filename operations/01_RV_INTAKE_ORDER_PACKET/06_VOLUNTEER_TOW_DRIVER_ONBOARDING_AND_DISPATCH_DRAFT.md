# [DRAFT — HOLD UNTIL MONDAY SPONSORSHIP & INSURANCE GO-LIVE]
# Volunteer Tow Driver Onboarding & Dispatch SOP (Squad 01 + Squad 06)

> **STATUS: [DRAFT — HOLD UNTIL MONDAY SPONSORSHIP & INSURANCE GO-LIVE]**  
> Do not execute live volunteer tow dispatches until Monday sponsorship activation (Fiscal Sponsor: **The Relief Foundation / EmergencyRV Partner Network**) and Track B disaster insurance riders are confirmed active.  
> **Grounding Source:** `antigravity-master-manifest.json` (v2.4.0) — `squad_01_logistics_supply_chain`, `squad_05_web_gis_map_dev`, `squad_06_financial_management`, `squad_07_legal_compliance_data_security`, `squad_10_quality_assurance`.

---

## 1. Operational Guardrails & Pre-Dispatch Gates

1. **Zero Uncoordinated Deployment (`central_hub`):** Never dispatch equipment, volunteer drivers, or trailers without a verified referral match from **United Way Space Coast (ESF 15)** or **EmergencyRV**.
2. **Track & Insurance Gate (`squad_01` / `squad_07`):**
   - **Track A (Donation):** Outright 501(c)(3) donation via EmergencyRV for permanent fleet housing or total-loss survivor placements (6–18 months).
   - **Track B (Loan):** 60–180 day fixed-term owner loan backed by a written **Bailment Agreement** and verified **disaster insurance rider**.
3. **On-Site Hookup Audit (`squad_10`):** Before any unit is dispatched to a survivor host site, confirm a dedicated **30A/50A circuit**, **potable water bib**, and **legal sewer/septic dump point** (`hookup_verified: true`), plus signed **Host Property Owner Consent** (`squad_05` / `squad_07`).
4. **Phase 1 Licensing Boundary (`squad_07`):** Volunteer drivers and unlicensed staff are restricted strictly to transport and non-licensed environmental stabilization (portable LGR dehumidifiers, spot coolers, generators). **Do NOT** perform permanent central HVAC work, breaker drops, or sewer taps without Florida DBPR Certified Class A/B licensing.

---

## 2. Volunteer Tow Driver Onboarding Checklist (Squad 01 + Squad 05)

Drivers enroll via the **Squad 05 Volunteer Driver Sign-Up Portal** (or SMS Flow 2: text `SEND HELP` to `727727`). All fields below must be verified before adding a driver to the active dispatch roster (`assigned_driver_id`):

| Check # | Onboarding Requirement | Verification Standard | Source Squad |
| :--- | :--- | :--- | :--- |
| **1** | **Driver Identity & Contact** | Government-issued driver's license, mobile phone, emergency contact | Squad 01 / 05 |
| **2** | **Tow Vehicle Specs & GVWR** | Tow vehicle year/make/model and towing capacity verified against trailer `gvwr_lbs` and `hitch_weight_lbs` | Squad 01 / 05 |
| **3** | **Hitch Class Verification** | Hitch receiver class and ball/weight-distribution rating matched to assigned trailer | Squad 05 / 10 |
| **4** | **In-Cab Brake Controller** | Installed, functional electric brake controller verified in tow vehicle | Squad 05 / 10 |
| **5** | **Accountable Plan Briefing** | Driver acknowledges IRS Pub 463 & Pub 3833 receipt, odometer, and `$166/night` GSA lodging rules | Squad 06 |
| **6** | **Privacy Shield Briefing** | Driver agrees to zero PII disclosure (no survivor names or street addresses on social media/public logs) | Squad 03 / 07 |

---

## 3. Pre-Tow Vehicle, Hitch & Brake Controller Inspection (Squad 10 + Squad 01)

Every tow pairing must pass the following mechanical checks (aligned with `squad_10_quality_assurance` 15-point checklist Items 1–3) before `delivery_clearance` can move from `HOLD_INSPECTION_PENDING` to `CLEARED_FOR_TOW`:

- [ ] **Tires (`squad_10` #1):** DOT date codes under 5 years, no sidewall dry-rot, cold PSI verified on all trailer tires.
- [ ] **Hitch & Coupler (`squad_10` #2):** Coupler latch mechanism locked, safety chains crossed under tongue, breakaway cable attached to tow vehicle frame (not hitch chains), and **7-pin electrical plug** verified (running lights, brake lights, turn signals).
- [ ] **Running Gear & Brake Controller (`squad_10` #3):** Wheel bearings greased; **electric drum brakes tested with the driver's in-cab brake controller** (verify gain adjustment and manual override actuation before leaving staging lot).
- [ ] **15-Point QA Sign-Off (`squad_10`):** Full `03_15_POINT_QA_INSPECTION_FORM.md` status is `PASSED_CLEARED_FOR_OCCUPANCY`.
- [ ] **6-Tote Kit & Bleach Safety (`squad_01`):** `$1,250` 6-tote move-in kit loaded and secured. **CRITICAL:** Concentrated unscented bleach must remain upright and **NEVER** be sealed inside the 5-gal bucket. Enforce Strict Do-Not-Donate guardrails (no used clothing, loose bedding, used furniture, standard household TP, powder detergents, glass containers, or opened/expired goods).

---

## 4. Dispatch Routing & Staging Hubs (Squad 01 + Squad 13)

- **Primary Staging Hubs (`global_environmental_variables`):**
  1. **Tony Rosa Community Center** (Palm Bay, FL)
  2. **Veterans Memorial Complex** (West Melbourne, FL)
  3. **Cocoa Relief Staging Depot** (Cocoa, FL)
- **Corporate Hardware Dock-to-Truck Pickups (`squad_02`):** When dispatched for Cooper & Hunter / Comfortside LLC clearinghouse pickups (`3550 NW 113th Ct, Doral, FL 33178`), drivers execute direct dock-to-truck loading at zero freight cost to the manufacturer.
- **Fleet Signage (`squad_13`):** Affix rear RV banner (*"Sponsor My Fuel to Florida | 100% Tax-Deductible | Scan to Fund This Haul"* with dynamic QR code to the `$250` Tier) and co-branded partner decals/magnets as issued.
- **Dispatch Output Record (`squad_01` `output_schema`):** Log `manifest_id`, `unit_id`, `track_type` (`TRACK_A_DONATION` or `TRACK_B_LOAN`), `trailer_specs` (`year_make_model`, `gvwr_lbs`, `hitch_weight_lbs`, `hookup_verified`), `tote_inventory_status`, `assigned_driver_id`, `staging_hub`, and `delivery_clearance`.

---

## 5. IRS Accountable Plan & Reimbursement Rules (Squad 06)

All volunteer driver travel expenses are governed by **Squad 06 (`squad_06_financial_management`)** under **IRS Publication 463** and **IRS Publication 3833**, funded through the restricted **Volunteer Driver Relocation Fund**.

### A. Mandatory Documentation (No Receipt = No Reimbursement)
To qualify as non-taxable reimbursements under the IRS Accountable Plan, drivers must submit a complete haul packet for every `dispatch_id`:
1. **Verified Haul Dispatch:** Approved `manifest_id` / `dispatch_id` from Squad 01 / Central Hub.
2. **Itemized Fuel Receipts:** Dated, itemized pump/merchant receipts showing gallons, price, and total (credit card summary slips alone are insufficient).
3. **Electronic Toll Records:** SunPass / E-PASS / toll-by-plate itemized statements matching dispatch dates and route.
4. **Odometer Logs:** Start and end odometer readings (with dashboard photo verification) for each leg of the haul.

### B. Lodging Cap — GSA FY 2026 Brevard Benchmark
- **Maximum Lodging Cap:** **`$166/night`** (`GSA_FY2026_LODGING_CAP_BREVARD = 166.0`).
- Drivers must prioritize partner room blocks (**Marriott Serve360**, **Hilton Global Foundation**, **Corpay / CLC Lodging**, **Hotel Engine Disaster Relief**) pre-negotiated at or below the `$166/night` GSA cap.
- Squad 06 audits `verified_lodging_cost` and sets `lodging_cap_compliant` (`true`/`false`) on every transaction. Amounts exceeding `$166/night` without prior written command approval are not reimbursable under the GSA-capped policy.

### C. `$0.14/mile` Charitable Deduction vs. 100% Receipt-Backed Reimbursement
Squad 06 strictly separates these two mutually exclusive tax/reimbursement paths:
- **Path 1 — 100% Receipt-Backed Actual Reimbursement (Accountable Plan):** Driver receives tax-free reimbursement for actual out-of-pocket fuel, tolls, and GSA-capped lodging (`<= $166/night`) supported by itemized receipts and odometer logs (or uses Foundation-issued **Pilot Company *Miles of Good™*** / **WEX Fleet** disaster cards).
- **Path 2 — `$0.14/mile` IRS Charitable Volunteer Mileage Rate (`IRS_VOLUNTEER_MILEAGE_RATE = 0.14`):** If a volunteer driver elects to claim a personal charitable mileage deduction on their own tax return for unreimbursed driving, the statutory rate is **`$0.14/mile`**. Drivers **cannot** double-dip by claiming `$0.14/mile` on miles for which fuel was already reimbursed or paid by Foundation fuel cards.

### D. Travel Advances & Excess Return Rule
- If a travel advance (`advance_issued`) is issued prior to dispatch, Squad 06 reconciles actual verified receipts against the advance upon haul completion:
  - `net_reimbursement_payable` = Verified receipts minus `advance_issued` (if positive).
  - `excess_due_back` = `advance_issued` minus verified receipts (if positive).
- **Mandatory Return:** Any `excess_due_back` **must be returned** to the Foundation within the Accountable Plan reconciliation window so the advance is not reclassified as taxable income.
