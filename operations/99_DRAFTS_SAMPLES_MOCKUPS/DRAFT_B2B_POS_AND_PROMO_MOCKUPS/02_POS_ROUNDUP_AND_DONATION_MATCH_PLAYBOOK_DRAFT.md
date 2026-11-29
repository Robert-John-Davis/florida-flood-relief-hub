# [DRAFT — HOLD FOR MONDAY GO-LIVE] POS Round-Up & Corporate Donation Match Playbook

> **HOLD NOTICE:** This document is a `[DRAFT]`. **DO NOT pitch or activate any live POS round-up, QR donation, or corporate match campaign** until Monday Fiscal Sponsorship (`FDACS-10100` active), Track B Insurance Rider, and Florida Legal Counsel sign-off are confirmed. Every POS round-up or match promotion with a for-profit business in Florida also requires **prior Written CCV Consent** (`Fla. Stat. § 496.414` — see `03_FL_CCV_COMPLIANCE_CONSENT_AND_LEDGER_DRAFT.md`).

**Owner Squads:** `squad_02_b2b_partnerships`, `squad_05_web_gis_map_dev`, `squad_06_financial_management`, `squad_12_innovation_cross_squad_lab`  
**Purpose:** Ensure Robert Davis and outreach volunteers know the **exact technical setup, processing fees, settlement/remittance flow, tax-receipt nuances, and "What NOT to Say"** for all 7 major POS systems—so we never look unprepared in front of a business owner.

---

## 1. At-a-Glance Comparison Matrix (All 7 Major POS Systems)

| POS System | Native Round-Up? | Recommended Setup | Typical Processing Fees | Settlement & Remittance Flow | Key Caveat / "What NOT to Say" |
|---|---|---|---|---|---|
| **1. Square POS** | **NO** | Non-taxable `$1` / `$5` **"Donation"** custom item + **Square Payment Link / Counter QR** | `2.6% + $0.10` in-person; `3.5% + $0.15` keyed; `2.9% + $0.30` online Payment Link | Settles in merchant's Square payout (**1 business day**); merchant remits to Foundation | **NEVER say** *"Just turn on Square's built-in round-up."* Square has no native checkout round-up. |
| **2. Clover POS** | **Via App Market** | Install **Donate at Checkout** (Zoomifi) or **360 Donations** from Clover App Market | Varies by merchant's Clover reseller/plan quote + app fee | Added as line item in **Clover Sales Activity**; settles in merchant payout -> merchant remits | **NEVER recommend** charity-locked apps like *Donate for Trees*; merchant must use an open-charity app. |
| **3. Toast POS** | **YES (Built-In)** | Enable **Toast Fundraising** in Toast Web (`toast.org`) — appears after tip screen, before signature/receipt | Handled via Toast / AOGF program terms | **AOGF (`toast.org`)** processes & disburses directly to verified 501(c)(3) (not merchant bank) | **NEVER promise** instant setup without checking AOGF directory; unavailable in **CA** & outside US. Use QR/menu-item fallback if not listed. |
| **4. Shopify POS** | **Via App Store** | **Shopify Payments** + POS tile app: **Donatly**, **Patron**, **DonateMate**, **GoodAPI**, or **ShoppingGives** | `2.6% + $0.10` (Basic in-person); GoodAPI adds `1.9%` on top of Stripe collection fee | **Donatly**: stays in store payout (store remits, Excel reports). **GoodAPI/ShoppingGives**: app-facilitated disbursement | **NEVER say** *"Use Stripe for Shopify POS in-person"* (Shopify requires Shopify Payments for in-person POS). Verify payout holder for CCV accounting. |
| **5. Stripe Terminal / Stripe POS** | **NO (Out-of-Box)** | Custom **Stripe Terminal API** round-up prompt OR **Fundraise Up** integration | `2.7% + $0.05` US in-person | Settles directly in unified **Stripe Dashboard** (`DONOR_WEBHOOK` compatible) | **NEVER tell** a non-technical shop owner Stripe Terminal has a 1-click native round-up toggle; requires custom code or 3rd-party app. |
| **6. Lightspeed Retail (X-Series)** | **Workaround** | Create non-taxable **"Donation"** custom product with `$1` / `$5` / custom or round-up modifiers | Standard merchant processor rate | Tracked in **X-Series Sales Reports**; settles to merchant -> merchant remits | **NEVER overlook** tax-exempt flag on the custom Donation item (must be **non-taxable**). |
| **7. NCR Voyix / Aloha** | **Enterprise Module** | Enable **NCR Charity Module** via NCR / dealer back-office admin configuration | Enterprise merchant acquiring rates | Line-item charity reporting; merchant settles and remits per CCV schedule | **NEVER tell** a shift manager they can turn it on from the front terminal; requires **dealer or corporate back-office admin access**. |

---

## 2. Detailed Per-POS Playbooks

### 2.1 Square POS
- **Reality Check:** Square has **no native round-up feature at checkout**. Attempting manual calculator round-ups at the register slows down lines and causes cashier errors.
- **Recommended Dual Setup:**
  1. **Register Button:** Create a **non-taxable** item in Square Item Library named `"Florida Flood Relief Donation"` with preset price variations (`$1.00`, `$5.00`, `$10.00`, or variable price).
  2. **Counter QR Fallback (Zero POS Friction):** Place our `4x6` Tent Card (`06_MOCKUP_3_COUNTER_QR_FLYER.html`) pointing directly to the Foundation's **501(c)(3) / Fiscal Sponsor donation page** (or a merchant Square Payment Link if the merchant prefers).
- **Fees:** `2.6% + $0.10` (in-person tap/dip/swipe), `3.5% + $0.15` (keyed-in), `2.9% + $0.30` (online Square Payment Link, no monthly fee).
- **Settlement & Remittance:** Funds settle into the merchant's Square bank payout (**1 business day**). Merchant exports the Item Sales Summary for `"Florida Flood Relief Donation"` and remits via ACH/check to the Fiscal Sponsor/Foundation under the Written CCV Consent schedule.
- **Tax-Receipt Nuance:** Because funds settle in the **merchant's** Square account, the customer's register receipt is **not** an IRS 501(c)(3) tax receipt. If a customer wants an instant tax-deductible receipt, direct them to scan the **Counter QR** (which goes directly to the 501(c)(3) portal).
- **What NOT to Say:** *"Just flip on Square's round-up setting."*

### 2.2 Clover POS
- **Technical Setup:** Merchant opens **Clover App Market** on Clover Mini, Flex, or Register and installs **Donate at Checkout** (by Zoomifi) or **360 Donations**. Configure preset round-up and flat-dollar prompts (`$1`, `$2`, `$5`) and assign the Foundation / Fiscal Sponsor campaign name.
- **Fees:** Processing fees follow the merchant's existing Clover reseller/plan quote, plus any app subscription fee shown in Clover App Market (merchant should verify their Clover plan dashboard).
- **Settlement & Remittance:** Selected donations appear as a line item on the Clover sale, are tracked in **Clover Sales Activity**, and settle into the **merchant's regular Clover payout**. The merchant remits collected totals to the Foundation/Fiscal Sponsor per the Written CCV Consent agreement.
- **Tax-Receipt Nuance:** Merchant-settled; customer register receipt is not a standalone 501(c)(3) tax receipt unless routed via direct QR.
- **What NOT to Say:** *"Install Donate for Trees"* (that app is locked to a specific national charity and cannot route to our Foundation).

### 2.3 Toast POS
- **Technical Setup:** In **Toast Web**, the restaurant/bar enables **Toast Fundraising** (`toast.org`) for Toast terminals (Go, Flex) and **Toast Kiosks**. At checkout, the round-up / flat-rate donation prompt appears **right after the tip screen and before signature/receipt**.
- **Settlement & Remittance (CRITICAL DIFFERENCE):** Unlike Square or Clover, Toast Fundraising funds are **processed and disbursed by AOGF (America's Online Giving Foundation / `toast.org`)**, **not** settled into the restaurant's bank account.
- **Directory Dependency & Fallback:** The Foundation (or Fiscal Sponsor) **must be verified and listed in Toast's AOGF charity directory** for the merchant to select us natively.
  - **If NOT yet listed in AOGF:** Do not stall—use a non-taxable `"Flood Relief Donation"` menu item (`$1`/`$5`) OR our Counter QR Flyer (`06_MOCKUP_3_COUNTER_QR_FLYER.html`).
- **Geographic Exclusion:** Toast Fundraising is **unavailable in California** and outside the US (not a blocker in Florida, but relevant for multi-state restaurant chains).
- **Tax-Receipt Nuance:** Because AOGF is a 501(c)(3) intermediary, AOGF handles automated charitable disbursement and reporting.
- **What NOT to Say:** *"You'll collect the money in your Toast payout and write us a check"* (for native Toast Fundraising, AOGF disburses directly).

### 2.4 Shopify POS
- **Technical Setup:** In-person Shopify POS **must use Shopify Payments** (`2.6% + $0.10` on Basic in-person; external Stripe is not permitted for in-person Shopify POS). Add a 1-tap round-up/custom donation tile via Shopify App Store:
  - **Donatly:** No app commission; funds stay with the store's Shopify Payments payout (store remits to Foundation); provides clean Excel reports for CCV accounting.
  - **Patron: Round Up Donations** / **DonateMate:** Configurable POS & online round-up/custom tiles.
  - **GoodAPI:** CCV-compliant tracking; charges Stripe collection fee + `1.9%` on GoodAPI.
  - **ShoppingGives:** Automated cause-marketing / CCV compliance tracking.
- **Settlement & Remittance:** Must verify per app whether funds remain in the **merchant's payout** (e.g., Donatly) or are **auto-disbursed** by the app (e.g., GoodAPI / ShoppingGives) so our Written CCV Consent agreement reflects the exact remittance party.
- **What NOT to Say:** *"Just connect your regular Stripe account to Shopify POS."*

### 2.5 Stripe Terminal / Stripe POS
- **Technical Setup:** Businesses using Stripe Terminal readers (BBPOS WisePOS E, Verifone P400, Tap to Pay, or Jovvie/WCPOS/FooSales) settle in-person payments at `2.7% + $0.05` (US in-person).
- **Round-Up Options:** Stripe Terminal has **no out-of-the-box native round-up UI**; it requires either custom Terminal API prompt logic or a nonprofit integration such as **Fundraise Up**.
- **Settlement & Webhook Alignment:** Funds settle directly in the unified **Stripe Dashboard** and can emit `DONOR_WEBHOOK` events compatible with `squad_05` / `squad_06` tracking.
- **What NOT to Say:** *"Stripe Terminal has a built-in round-up switch you can turn on in 30 seconds."*

### 2.6 Lightspeed Retail (X-Series)
- **Technical Setup:** Create a **non-taxable** custom product named `"Florida Flood Relief Donation"` with quick-select modifiers (`$1`, `$5`, `$10`, or custom round-up amount) on the register quick-keys.
- **Settlement & Remittance:** Tracked in **X-Series Sales Reports**; funds settle to the merchant's regular payout, and the merchant remits to the Foundation/Fiscal Sponsor.
- **What NOT to Say:** *"Just ring it up as a regular taxable retail item"* (collecting sales tax on a charitable donation creates accounting and FL Department of Revenue issues).

### 2.7 NCR Voyix / Aloha
- **Technical Setup:** Enterprise restaurants and retailers on NCR Voyix (Aloha / Silver) use the **NCR Charity Module** to trigger terminal round-up prompts.
- **Administrative Reality:** Front-of-house managers **cannot** enable this on the fly; it requires **NCR or authorized dealer back-office admin configuration** and corporate approval.
- **Settlement & Remittance:** Tracked via NCR back-office charity reporting; merchant settles and remits per Written CCV Consent terms.
- **What NOT to Say:** *"Your shift lead can turn this on from the POS screen right now."*

---

## 3. Corporate Donation Match Mechanics (`squad_05`, `squad_06`, `squad_02`)

### 3.1 Double the Donation Integration
- **Pricing & Tiers:**
  - **Essentials Plan:** Pay-as-you-go for nonprofits under **`$500,000`** annual revenue (ideal for Day-1 / Phase 1 launch).
  - **Standard Plan:** **`$999/year`** for unlimited integrations and full API access.
- **How It Works:**
  1. Embedded employer-search widget on the `squad_05` Donate & Matching Engine checkout page (and linked from `SEND HELP` to `727727` Flow 3).
  2. Donor types their employer name (e.g., *AAON*, *L3Harris*, *SpaceX*, *Northrop Grumman*, *Disney*, *Bank of America*, etc. — if participating in corporate matching).
  3. System emails the donor their employer's exact match form/portal link and notifies `squad_06` for follow-up tracking.

### 3.2 Three Corporate Match Models for B2B Partners
1. **1:1 Employee / Customer Match:** Business matches customer POS round-ups or employee gifts dollar-for-dollar up to a stated cap (e.g., *"Up to `$2,500`"* — cap MUST be stated in CCV disclosures).
2. **2:1 Employee Match (e.g., AAON Social Impact):** Business matches employee donations 2:1 into a designated restricted fund.
3. **Unit-Triggered Match:** Business matches every `$250` Driver Fuel & Tolls tier or `$1,250` 6-Tote Move-In Kit funded by customers/employees.

### 3.3 Restricted Fund Routing (`squad_06_financial_management`)
Every POS remittance and corporate match check/ACH **must** be coded into one of the Foundation's three segregated funds:
1. **Volunteer Driver Relocation Fund** (supports `$250–$500` tow relocations, Pilot/WEX fuel, and `$166/night` GSA-capped lodging).
2. **Hardware Procurement Fund** (supports `$1,500` commercial LGR dehumidifiers, `$3,500` Mobile Cold-Chain Triage Kits, `$1,250` 6-tote kits, and portable stabilization gear).
3. **General Relief Operating Fund** (supports staging hub ops, insurance, and admin compliance).
