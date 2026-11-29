# [DRAFT — HOLD UNTIL MONDAY SPONSORSHIP & INSURANCE GO-LIVE]

# FDACS, Sunbiz & IRS Form 1023 Filing Checklist

**Project:** Disaster Relief and Energy Equity Foundation — Florida Flood Relief Initiative (v2.4.0)  
**Owner Squad:** `squad_07_legal_compliance_data_security` (Legal Compliance, Regulatory & Data Security Squad)  
**Founder & Lead Operations:** Robert Davis (15+ Years Commercial HVAC & Industrial Refrigeration, Universal EPA 608)  
**Source Grounding:** `/home/antigravity/upload/antigravity-master-manifest.json` (Release Date: `2026-11-28`)  
**Target Operational Launch (PMU Phase 5):** December 14, 2026  

> **HOLD NOTICE:** This document is a **DRAFT** grounded strictly in `antigravity-master-manifest.json`. Do not execute external filings or public commitments until Monday sponsorship and insurance go-live confirmations are completed.

---

## 1. Current Manifest Environment Status

Per `global_environmental_variables` in `antigravity-master-manifest.json`:

| Variable | Current Manifest Value |
| :--- | :--- |
| `FISCAL_SPONSOR_STATUS` | `ACTIVE` |
| `FISCAL_SPONSOR_NAME` | `The Relief Foundation / EmergencyRV Partner Network` |
| `FL_SUNBIZ_STATUS` | `PENDING_FILE_70` |
| `IRS_FORM_1023_TYPE` | `FULL_1023_600_FEE` |
| `FDACS_REGISTRATION` | `FDACS_10100_ACTIVE` |
| `FL_SALES_TAX_EXEMPTION` | `FL_FORM_DR5_PENDING_APPROVAL` |

---

## 2. Fast-Start Fiscal Sponsorship Bridge (Interim Go-Live)

- [ ] Confirm active 3–7 day fast-start fiscal sponsorship coverage via **The Relief Foundation**, **Givinga Foundation**, or **Fiscal Sponsorship Allies** (`FISCAL_SPONSOR_NAME`: `The Relief Foundation / EmergencyRV Partner Network`).
- [ ] Confirm disaster insurance rider readiness for Track B RV bailment operations prior to Monday go-live.
- [ ] Align Phase 1 fiscal & partner tasks (`squad_09_project_management_unit`, `phase_1_nov_28_30`: Sunbiz incorporation, fiscal sponsorship, FDACS, SAM.gov, Cooper & Hunter pitch).

---

## 3. Florida Non-Profit Corporation Incorporation (Sunbiz)

- [ ] **Filing & Fee:** File Florida Non-Profit Corporation Articles of Incorporation via Sunbiz (**$70 fee**; current status: `PENDING_FILE_70`).
- [ ] **Board Composition:** Appoint **3+ unrelated board directors** to satisfy independent governance requirements.
- [ ] **Board Compensation & Recusal Rule:**
  - Any executive/officer compensation must be **reasonable compensation based on nonprofit surveys**.
  - **Mandatory Recusal:** The founder (Robert Davis) **must recuse** from any board vote on his own salary/compensation.
  - **Documentation:** Record the survey basis, recusal, and vote outcome explicitly in **board minutes**.

---

## 4. Federal Tax-Exempt Application (IRS Form 1023)

- [ ] **Application Type:** Prepare and submit **Full IRS Form 1023** (`FULL_1023_600_FEE`), **not** Form 1023-EZ.
- [ ] **Filing Fee:** **$600 fee via Pay.gov**.
- [ ] **Rationale:** Full Form 1023 bypasses the **$50,000** annual gross receipts cap associated with Form 1023-EZ.

---

## 5. Florida Charitable Solicitation & Digital Crowdfunding Compliance

- [ ] **FDACS-10100 (Chapter 496, Florida Statutes):** Maintain active charitable solicitation registration under **Chapter 496 F.S.** (`FDACS_REGISTRATION: FDACS_10100_ACTIVE`).
- [ ] **Charleston Principles Compliance:** Enforce **Charleston Principles** standards for digital crowdfunding and online solicitation portals (including `squad_05` Donate & Matching Engine, Stripe webhooks, Double the Donation, and `squad_13` SMS shortcode `SEND HELP` to `727727`).

---

## 6. Florida Sales Tax Exemption (Form DR-5 / Form DR-14)

- [ ] **Application:** Submit **Florida Form DR-5** for sales tax exemption (current status: `FL_FORM_DR5_PENDING_APPROVAL`).
- [ ] **Certificate Issuance:** Obtain and file **Florida Form DR-14** (Consumer's Certificate of Exemption) upon approval before claiming state sales tax exemption on direct foundation purchases.

---

## 7. Strict Entity Separation (501(c)(3) Foundation vs. For-Profit LLC)

- [ ] **Corporate & Financial Firewall:** Maintain **strict separation** between:
  1. The **501(c)(3) Foundation** (*Disaster Relief and Energy Equity Foundation*), and
  2. The **for-profit LLC** pursuing **SAM.gov / FEMA Region 4 contracting** under **NAICS 238220** and **NAICS 811310**.
- [ ] **No Commingling:** Separate bank accounts, accounting ledgers, contracts, insurance policies, and equipment title/inventory between the 501(c)(3) Foundation and the for-profit LLC.
- [ ] **Tax & Procurement Integrity:** Ensure corporate equipment donations (e.g., Cooper & Hunter / Comfortside LLC Inventory Clearinghouse Model under IRC § 170(e)(3) and IRS Pub 526) flow exclusively to the qualified 501(c)(3) / fiscal sponsor structure, never to the for-profit contracting LLC.

---

## 8. Related Legal & Operational Guardrails (`squad_07_legal_compliance_data_security`)

- **Phase 1 DBPR Licensing Boundaries:**
  - Phase 1 is restricted **strictly to non-licensed environmental stabilization** (portable LGR dehumidifiers, spot coolers, generators).
  - **Prohibited without License:** Unlicensed staff/volunteers are forbidden from performing permanent central HVAC work, breaker drops, or sewer taps until licensed under **Florida DBPR Certified Class A/B**.
- **Track B RV Bailment Contracts:**
  - **60–180 day** fixed-term written bailment agreement with RV owner.
  - Backed by a **disaster insurance rider**.
  - Foundation return guarantee to return the unit in **equal or better condition**.
- **Survivor Occupancy Agreements:**
  - Issue a **revocable temporary emergency occupancy license** (explicitly **not** a standard residential lease).
  - Require **property owner consent**.
  - Enforce mechanical rules (**rapid-dissolve RV toilet paper only**, **no modifications**).
  - Complete **pre/post 15-point inspection** (`squad_10_quality_assurance`) and maintain a **repair & cleaning reserve**.
- **Privacy Shield:**
  - Zero PII disclosure in public reports, press releases, or GIS maps (generalize public coordinates to neighborhood/zip-code level).

---

## 9. Squad 07 Compliance Audit Sign-Off Schema

All compliance audits emitted by `squad_07_legal_compliance_data_security` must conform to the manifest `output_schema` required fields:
- `compliance_audit_id` (string)
- `audit_target` (string)
- `status` (string)
- `findings` (string)
- `risk_mitigation_action` (string)
- `statutory_references` (array of strings, optional)
- `sign_off_granted` (boolean)
