# Florida Flood Relief Hub — Disaster Reactors (v2.4.0)

Operational repository for the **Disaster Relief and Energy Equity Foundation — Florida Flood Relief Initiative**.

> **Pre-Launch Gate:** All drafts, outreach packs, and mockups are under `HOLD_FOR_MONDAY_GO_LIVE` pending Fiscal Sponsorship, Track B Disaster Insurance Rider, and Florida legal counsel sign-off.

## Structure
- `disaster_reactors/` — FastAPI + SQLite Central Coordinator Hub (`main.py`, `static/index.html`)
- `operations/` — Command Center checklists, RV Intake & 18-Point QA Order Packet, Core Policies, Squad Playbooks, and separated `99_DRAFTS_SAMPLES_MOCKUPS/`
- `artifacts/` — Interactive HTML previews and Squad 13 merch/fleet mockups
- `tests_e2e/` — End-to-end & Tier 5 adversarial test suite
- `antigravity-master-manifest.json` — Master multi-agent operational manifest

## Quickstart (Local)
```bash
pip install -r requirements.txt
python -m uvicorn disaster_reactors.main:app --host 127.0.0.1 --port 8000
```
Then open `http://127.0.0.1:8000` in your browser.
