# [DRAFT — HOLD UNTIL MONDAY GO-LIVE]

# Sequenced Grants Roadmap & Eligibility Matrix

**Owner Squads:** `squad_08_grant_writing_funding` | `squad_06_financial_management` | `squad_07_legal_compliance_data_security`  
**Source Grounding:** `/home/antigravity/upload/antigravity-master-manifest.json` (v2.4.0, `2026-11-28`)  
**Status:** `DRAFT_HOLD_FOR_MONDAY_GO_LIVE` — Do not submit until Gate 0 (Fiscal Sponsorship + Track B Insurance Rider + FL Counsel Sign-Off) is confirmed.

---

## 1. Sequenced Phased Funding Roadmap (Phase A → Phase B → Phase C)

Because the Foundation is currently in pre-incorporation / pre-1023 status (`FL_SUNBIZ_STATUS: PENDING_FILE_70`, `IRS_FORM_1023_TYPE: FULL_1023_600_FEE`), grant applications **must** be sequenced by legal eligibility:

### Phase A: Immediate (Day 1–14) — Via Fiscal Sponsor / Florida VOAD MOU
- **Target Channels:**
  1. **Corporate Foundations (`F15`):** Generac Gives, Home Depot / Lowe's, Marriott Serve360 & Hilton Global Foundation, AAON Social Impact.
  2. **Florida Disaster Fund (`F12` — Immediate/Short-Term Track):** Volunteer Florida Foundation via Florida VOAD member partnership or MOU with Volunteer Florida.
- **Eligibility Mechanism:** Operate under an active **3–7 day fast-start Fiscal Sponsorship Agreement** (`FISCAL_SPONSOR_NAME`: `The Relief Foundation / EmergencyRV Partner Network`; candidates: **The Relief Foundation**, **Givinga Foundation**, **Fiscal Sponsorship Allies**).
- **Parallel Legal Track:** File Florida Non-Profit Corporation on Sunbiz (`PENDING_FILE_70`, `$70` fee, 3+ unrelated board directors) and prepare Full IRS Form 1023 (`FULL_1023_600_FEE`, `$600` fee via Pay.gov).

### Phase B: Near-Term (30–180 Days) — Local Government Pass-Through / Post-1023
- **Target Channels:**
  1. **FEMA Public Assistance (PA) Category B (`F13`):** Emergency Protective Measures (44 CFR Part 206 Subparts G & H; 75% federal cost-share).
  2. **HUD CDBG-DR (`F13`):** Community Development Block Grant — Disaster Recovery via State/Local Government subrecipient agreements.
- **Eligibility Mechanism:**
  - While pre-1023 or operating via mobile staging hubs rather than Foundation-owned PNP facilities, pursue **Local Government Pass-Through / Subrecipient** arrangements with Brevard County / municipal emergency management.
  - Once IRS Form 1023 determination is received and any qualifying PNP facility is owned/operated, direct PNP eligibility may be evaluated.
  - Maintain **strict firewall** between the 501(c)(3) Foundation and the for-profit LLC pursuing SAM.gov / FEMA Region 4 contracting (`NAICS 238220` / `811310`).

### Phase C: Long-Term (6–18+ Months) — Branch 2 Permanent National Energy Equity
- **Target Channels:**
  1. **HHS LIHEAP (`F14`):** Low Income Home Energy Assistance Program (60% State Median Income cap; utility/crisis cooling).
  2. **DOE WAP (`F14`):** Weatherization Assistance Program (10 CFR Part 440; `<= 200%` FPL; HVAC remediation, mini-splits, heat pumps, insulation).
- **Eligibility Mechanism:** Partner/subcontract through **FloridaCommerce** (State administering agency) and designated local **Community Action Agencies (CAAs)**, contingent on **Florida DBPR Certified Class A/B** HVAC licensing (or licensed subcontractor).

---

## 2. Exact Blockers & Compliance Matrix

| Blocker / Requirement | Current Status in Manifest | Affected Phases | Required Action to Clear |
| :--- | :--- | :--- | :--- |
| **Fiscal Sponsorship Activation** | `FISCAL_SPONSOR_STATUS: ACTIVE` (pending Monday confirmation) | Phase A | Execute 3–7 day agreement with **The Relief Foundation**, **Givinga Foundation**, or **Fiscal Sponsorship Allies**; obtain EIN & signatory letter. |
| **Florida Sunbiz Non-Profit Filing** | `PENDING_FILE_70` | Phase A (parallel) / Phase B | File Articles of Incorporation (`$70` fee); seat **3+ unrelated board directors**; adopt recusal rule for founder compensation in board minutes. |
| **IRS Form 1023 Determination** | `FULL_1023_600_FEE` | Phase B / Phase C | Submit **Full Form 1023** (`$600` fee via Pay.gov), bypassing `$50,000` gross receipts cap of Form 1023-EZ. |
| **FDACS Charitable Registration** | `FDACS_10100_ACTIVE` | Phase A–C | Maintain active **FDACS-10100** registration under **Chapter 496, F.S.** and enforce **Charleston Principles** for digital crowdfunding. |
| **FL Sales Tax Exemption** | `FL_FORM_DR5_PENDING_APPROVAL` | Phase A–C | Obtain **Form DR-14** (Consumer's Certificate of Exemption) upon DR-5 approval before claiming FL sales tax exemption on direct Foundation purchases. |
| **DBPR Certified Class A/B License** | Phase 1 Unlicensed Stabilization Only | Phase C (Branch 2) | **Phase 1:** Portable stabilization only (LGR dehumidifiers, spot coolers, generators). **Phase 2+:** Permanent mini-split/heat pump installs require **DBPR Certified Class A/B** license or licensed subcontractor. |
| **2 CFR 200 Uniform Guidance** | Required for Federal Grants | Phase B & Phase C | Implement `§ 200.404` reasonable cost controls, `§ 200.318(i)` procurement history & vendor selection records, SAM.gov UEI, and auditable performance reporting. |
| **501(c)(3) vs. LLC Firewall** | Mandatory Policy (`squad_07`, `squad_08`) | Phase B & Phase C | Strict legal, bank account, ledger, insurance, and procurement separation between 501(c)(3) Foundation and for-profit LLC (`NAICS 238220` / `811310`). |

---

## 3. Standardized Unit-Cost & Restricted Fund Budget Reference (`squad_06`)

All grant budgets, LOI requests, and financial reports must map strictly to `squad_06_financial_management` restricted funds and manifest unit costs:

### 3.1 Restricted Fund Segregation
1. **`Volunteer Driver Relocation Fund` (Restricted):** Tow driver fuel, electronic tolls, and GSA-capped emergency lodging.
2. **`Hardware Procurement Fund` (Restricted):** Commercial LGR dehumidifiers, spot coolers, generators, 6-tote move-in kits, and mobile cold-chain triage kits.
3. **`General Relief Operating Fund`:** Core administrative, compliance, staging hub utilities/permits, and insurance rider costs.

### 3.2 Standardized Manifest Unit Costs & Caps
- **6-Tote Survivor Move-In Kit (`$1,250.00` per unit):**
  - Priority 1 Cleanup & Tools: **`$240.00`**
  - Tote 1 Water & Hookup: **`$180.00`**
  - Tote 2 Food & Kitchen: **`$260.00`**
  - Tote 3 Bedding & Linens: **`$220.00`**
  - Tote 4 Hygiene & First Aid: **`$160.00`**
  - Tote 6 Power & Lighting: **`$190.00`**
  - *Total Verified Sum:* `$240 + $180 + $260 + $220 + $160 + $190 = $1,250.00`
- **Lodging Cap:** **`$166.00/night`** (GSA FY 2026 Per Diem — Brevard County).
- **Mileage vs. Actuals (`IRS Pub 463` & `IRS Pub 3833`):**
  - Charitable volunteer mileage deduction: **`$0.14/mile`**.
  - Accountable Plan reimbursement: **100% receipt-backed actuals** (verified haul dispatch, itemized fuel receipts, electronic toll records, odometer logs; mandatory return of excess advances).
- **Donor Stewardship Benchmarks (`squad_03` / `squad_06`):**
  - **`$250`**: Driver Fuel & Tolls (`Sponsor a Tow` range: `$250–$500` per relocation)
  - **`$1,500`**: Commercial LGR Dehumidifier
  - **`$3,500`**: Mobile Cold-Chain Triage Kit
