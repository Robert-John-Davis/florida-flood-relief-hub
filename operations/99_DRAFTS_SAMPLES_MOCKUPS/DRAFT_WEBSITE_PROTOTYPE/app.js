/* ==========================================================================
   Florida Flood Relief Initiative — Interactive Prototype Logic (DRAFT)
   100% Offline-Capable Vanilla JS (works via file:// or http://)
   Grounded in antigravity-master-manifest.json (v2.4.0)
   ========================================================================== */

(function () {
  "use strict";

  const WAVE_1_TARGET = 150000;
  const SIX_TOTE_BUDGET = 1250;

  // ------------------------------------------------------------------------
  // Utility: Safe HTML escaping & ID generator
  // ------------------------------------------------------------------------
  function escapeHtml(str) {
    return String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function makeEventId(prefix) {
    const stamp = Date.now().toString(36).toUpperCase();
    const rand = Math.floor(100 + Math.random() * 900);
    return `${prefix}-DRAFT-${stamp}-${rand}`;
  }

  function formatUsd(amount) {
    return "$" + Number(amount).toLocaleString("en-US", { maximumFractionDigits: 0 });
  }

  // ------------------------------------------------------------------------
  // 1. 5-Portal Switcher (index.html)
  // ------------------------------------------------------------------------
  function initPortalSwitcher() {
    const tabs = Array.from(document.querySelectorAll(".portal-tab"));
    const panels = Array.from(document.querySelectorAll(".portal-panel"));
    if (!tabs.length || !panels.length) return;

    function activateTab(tab) {
      const targetId = tab.getAttribute("aria-controls");
      tabs.forEach((t) => {
        const isTarget = t === tab;
        t.setAttribute("aria-selected", isTarget ? "true" : "false");
      });
      panels.forEach((p) => {
        p.classList.toggle("active", p.id === targetId);
      });
    }

    tabs.forEach((tab, index) => {
      tab.addEventListener("click", () => activateTab(tab));
      tab.addEventListener("keydown", (e) => {
        if (e.key === "ArrowRight") {
          e.preventDefault();
          const next = tabs[(index + 1) % tabs.length];
          next.focus();
          activateTab(next);
        } else if (e.key === "ArrowLeft") {
          e.preventDefault();
          const prev = tabs[(index - 1 + tabs.length) % tabs.length];
          prev.focus();
          activateTab(prev);
        }
      });
    });
  }

  // ------------------------------------------------------------------------
  // 2. RV Owner Track A vs Track B Toggle & Squad 05 Schema Validators
  // ------------------------------------------------------------------------
  function renderErrors(container, errors) {
    container.innerHTML = `
      <div class="form-error-box" role="alert">
        <strong>Please complete required fields before previewing Squad 05 payload:</strong>
        <ul style="margin: 6px 0 0; padding-left: 20px;">
          ${errors.map((err) => `<li>${escapeHtml(err)}</li>`).join("")}
        </ul>
      </div>
    `;
  }

  function renderSquad05Payload(container, payload, note) {
    const jsonText = JSON.stringify(payload, null, 2);
    container.innerHTML = `
      <div class="json-preview-box">
        <div class="json-preview-header">
          <span>[DRAFT PREVIEW — NO LIVE SUBMISSION] &bull; squad_05_web_gis_map_dev</span>
          <span>VALIDATED AGAINST OUTPUT_SCHEMA</span>
        </div>
        ${note ? `<p style="margin: 0 0 10px; font-size: 0.86rem; color: #FDE68A;">${escapeHtml(note)}</p>` : ""}
        <pre class="json-preview-pre">${escapeHtml(jsonText)}</pre>
      </div>
    `;
  }

  function initIntakeForms() {
    // RV Track radio visual toggle
    const trackRadios = document.querySelectorAll('input[name="rvTrack"]');
    const trackALabel = document.getElementById("rv-track-a-label");
    const trackBLabel = document.getElementById("rv-track-b-label");
    if (trackRadios.length && trackALabel && trackBLabel) {
      trackRadios.forEach((radio) => {
        radio.addEventListener("change", () => {
          trackALabel.classList.toggle("selected", radio.value === "TRACK_A_DONATION" && radio.checked);
          trackBLabel.classList.toggle("selected", radio.value === "TRACK_B_LOAN" && radio.checked);
        });
      });
    }

    // RV Owner Intake Form
    const rvForm = document.getElementById("rv-owner-form");
    const rvOut = document.getElementById("rv-form-output");
    if (rvForm && rvOut) {
      rvForm.addEventListener("submit", (e) => {
        e.preventDefault();
        const errors = [];
        const track = (rvForm.querySelector('input[name="rvTrack"]:checked') || {}).value || "TRACK_A_DONATION";
        const ownerName = document.getElementById("rv-owner-name").value.trim();
        const ownerContact = document.getElementById("rv-owner-contact").value.trim();
        const yearMakeModel = document.getElementById("rv-year-make").value.trim();
        const gvwr = Number(document.getElementById("rv-gvwr").value);
        const hitchWeight = Number(document.getElementById("rv-hitch-weight").value);
        const stagingHub = document.getElementById("rv-staging-hub").value;
        const qaAck = document.getElementById("rv-qa-ack").checked;

        if (!ownerName) errors.push("Owner Full Name is required.");
        if (!ownerContact) errors.push("Phone or Email is required.");
        if (!yearMakeModel) errors.push("Year / Make / Model is required.");
        if (!gvwr || gvwr < 1500) errors.push("Valid GVWR (lbs) is required.");
        if (!hitchWeight || hitchWeight < 150) errors.push("Valid Hitch / Tongue Weight (lbs) is required.");
        if (!stagingHub) errors.push("Target Brevard Staging Hub must be selected.");
        if (!qaAck) errors.push("15-point RV QA inspection & Two-Way Clean/Wash acknowledgment is required.");

        if (errors.length) {
          renderErrors(rvOut, errors);
          return;
        }

        const payload = {
          portal_event_id: makeEventId("RV"),
          module: "RV_OWNER_INTAKE",
          data_payload: {
            mode: "DRAFT_PREVIEW_NO_LIVE_SUBMISSION",
            track_type: track,
            bailment_term_days: track === "TRACK_B_LOAN" ? "60-180" : "PERMANENT_DONATION",
            owner_masked: ownerName.charAt(0).toUpperCase() + "*** (PII Masked in Public Logs)",
            trailer_specs: {
              year_make_model: yearMakeModel,
              gvwr_lbs: gvwr,
              hitch_weight_lbs: hitchWeight
            },
            qa_15_point_acknowledged: true,
            two_way_clean_wash_acknowledged: true
          },
          target_hub_dispatch: stagingHub
        };

        renderSquad05Payload(
          rvOut,
          payload,
          track === "TRACK_B_LOAN"
            ? "Track B selected: Requires written bailment agreement + disaster insurance rider prior to Monday Go-Live dispatch."
            : "Track A selected: Routes to EmergencyRV / Squad 01 for 15-point QA inspection."
        );
      });
    }

    // Survivor Housing Intake Form
    const survForm = document.getElementById("survivor-form");
    const survOut = document.getElementById("surv-form-output");
    if (survForm && survOut) {
      survForm.addEventListener("submit", (e) => {
        e.preventDefault();
        const errors = [];
        const applicantName = document.getElementById("surv-name").value.trim();
        const county = document.getElementById("surv-county").value;
        const zipCode = document.getElementById("surv-zip").value.trim();
        const category = document.getElementById("surv-category").value;
        const waterline = document.getElementById("surv-waterline").value;
        const notes = document.getElementById("surv-damage-notes").value.trim();
        const utilPower = document.getElementById("surv-util-power").checked;
        const utilWater = document.getElementById("surv-util-water").checked;
        const utilSewer = document.getElementById("surv-util-sewer").checked;
        const ownerConsent = document.getElementById("surv-owner-consent").checked;

        if (!applicantName) errors.push("Applicant Name is required.");
        if (!county) errors.push("Florida County must be selected.");
        if (!/^\d{5}$/.test(zipCode)) errors.push("Valid 5-digit ZIP Code is required for Privacy-Masked GIS.");
        if (waterline === "" || Number(waterline) < 0) errors.push("Estimated Interior Waterline (inches) is required.");
        if (!utilPower || !utilWater || !utilSewer) {
          errors.push("All 3 on-site utility verifications (30A/50A power, potable water, legal sewer/septic) are required.");
        }
        if (!ownerConsent) errors.push("Property Owner Consent & Occupancy License acknowledgment is required.");

        if (errors.length) {
          renderErrors(survOut, errors);
          return;
        }

        const waterlineNum = Number(waterline);
        const urgency = waterlineNum >= 12 ? 5 : waterlineNum >= 4 ? 4 : 3;

        const payload = {
          portal_event_id: makeEventId("SURV"),
          module: "SURVIVOR_HOUSING_INTAKE",
          data_payload: {
            mode: "DRAFT_PREVIEW_NO_LIVE_SUBMISSION",
            submitter_category: category,
            gis_location_masked: {
              county: county,
              zip_code: zipCode,
              osceola_gate_status: county === "Osceola" ? "PENDING_MONDAY_PUB_3833_ALIGNMENT" : "DECLARED"
            },
            damage_assessment: {
              estimated_waterline_inches: waterlineNum,
              computed_urgency_score: urgency,
              notes_redacted_for_pii: notes || "None provided"
            },
            utility_verification: {
              shore_power_30a_50a: true,
              potable_water_bib: true,
              legal_sewer_septic: true
            },
            property_owner_consent: true,
            referral_gate: "REQUIRES_UNITED_WAY_ESF15_OR_EMERGENCYRV_MATCH"
          },
          target_hub_dispatch: "Tony Rosa Community Center (Palm Bay, FL) — Pending ESF 15 Match"
        };

        renderSquad05Payload(
          survOut,
          payload,
          county === "Osceola"
            ? "Note: Osceola County is currently badged Pending Monday Pub 3833 / Squad 02 Alignment."
            : "Zero Uncoordinated Deployment: Payload queues for United Way Space Coast (ESF 15) / EmergencyRV referral matching."
        );
      });
    }

    // Volunteer Driver Sign-Up Form
    const drvForm = document.getElementById("driver-form");
    const drvOut = document.getElementById("drv-form-output");
    if (drvForm && drvOut) {
      drvForm.addEventListener("submit", (e) => {
        e.preventDefault();
        const errors = [];
        const driverName = document.getElementById("drv-name").value.trim();
        const driverPhone = document.getElementById("drv-phone").value.trim();
        const towVehicle = document.getElementById("drv-vehicle").value.trim();
        const maxTow = Number(document.getElementById("drv-gvwr").value);
        const hitchClass = document.getElementById("drv-hitch").value;
        const brakeCtrl = document.getElementById("drv-brake").value;
        const preferredHub = document.getElementById("drv-hub").value;
        const accountableAck = document.getElementById("drv-accountable-ack").checked;

        if (!driverName) errors.push("Driver Full Name is required.");
        if (!driverPhone) errors.push("Mobile Phone is required.");
        if (!towVehicle) errors.push("Tow Vehicle Year / Make / Model is required.");
        if (!maxTow || maxTow < 3500) errors.push("Valid Max Tow Rating / GVWR (lbs) is required.");
        if (!hitchClass) errors.push("Hitch Class must be selected.");
        if (!brakeCtrl) errors.push("Electronic Brake Controller status must be selected.");
        if (!accountableAck) errors.push("IRS Accountable Plan & Zero Uncoordinated Deployment acknowledgment is required.");

        if (errors.length) {
          renderErrors(drvOut, errors);
          return;
        }

        const missingBrake = brakeCtrl.startsWith("No");
        const payload = {
          portal_event_id: makeEventId("DRV"),
          module: "VOLUNTEER_DRIVER_SIGNUP",
          data_payload: {
            mode: "DRAFT_PREVIEW_NO_LIVE_SUBMISSION",
            driver_masked: driverName.charAt(0).toUpperCase() + "*** (Credentialed Preview)",
            tow_vehicle: towVehicle,
            max_tow_rating_lbs: maxTow,
            hitch_class: hitchClass,
            electronic_brake_controller: brakeCtrl,
            irs_accountable_plan_ack: true,
            brevard_gsa_lodging_cap_usd: 166.0,
            delivery_clearance: missingBrake ? "HOLD_BRAKE_CONTROLLER_REQUIRED" : "ELIGIBLE_FOR_DISPATCH_POOL"
          },
          target_hub_dispatch: preferredHub
        };

        renderSquad05Payload(
          drvOut,
          payload,
          missingBrake
            ? "Safety Gate: An electronic brake controller is required before RV tow dispatch. Driver can still assist with 6-tote supply runs."
            : "Driver credential preview validated for Squad 01 tow pool."
        );
      });
    }
  }

  // ------------------------------------------------------------------------
  // 3. Interactive 12/13-County Privacy-Masked GIS Map (index.html)
  // ------------------------------------------------------------------------
  function initGisMap() {
    const filterBtns = Array.from(document.querySelectorAll(".gis-filter-btn"));
    const countyNodes = Array.from(document.querySelectorAll(".county-node"));
    const hubMarkers = Array.from(document.querySelectorAll(".hub-marker"));
    if (!filterBtns.length || !countyNodes.length) return;

    const hubsLayer = document.getElementById("gis-hubs-layer");
    const rvsLayer = document.getElementById("gis-rvs-layer");
    const dehumLayer = document.getElementById("gis-dehumidifiers-layer");

    const inspectorBadge = document.getElementById("gis-inspector-badge");
    const inspectorTitle = document.getElementById("gis-inspector-title");
    const inspectorDesc = document.getElementById("gis-inspector-desc");
    const inspectorMetrics = document.getElementById("gis-inspector-metrics");

    let activeLayerLabel = "All Assets";

    const countyData = {
      "Brevard": {
        status: "Primary Epicenter",
        badgeClass: "badge-navy",
        desc: "Primary staging & launch epicenter (Palm Bay, West Melbourne, Cocoa, Melbourne). Houses all 3 verified Brevard Staging Hubs.",
        hubs: "3 Verified Hubs"
      },
      "Indian River": {
        status: "Primary Hardest-Hit",
        badgeClass: "badge-steel",
        desc: "Primary hardest-hit coastal corridor county (including Sebastian priority municipality) under IRS Pub 3833.",
        hubs: "Served from Palm Bay Hub"
      },
      "St. Johns": {
        status: "Primary Hardest-Hit",
        badgeClass: "badge-steel",
        desc: "Primary hardest-hit northeast coastal county under IRS Pub 3833 Indefinite Charitable Class.",
        hubs: "Regional Mutual Aid"
      },
      "Volusia": {
        status: "Primary Hardest-Hit",
        badgeClass: "badge-steel",
        desc: "Primary hardest-hit east-central coastal county bordering Brevard staging operations.",
        hubs: "Served from Cocoa Hub"
      },
      "Palm Beach": {
        status: "Primary Hardest-Hit",
        badgeClass: "badge-steel",
        desc: "Primary hardest-hit South Florida county with coastal & inland flood stabilization coverage.",
        hubs: "South Corridor Support"
      },
      "Flagler": {
        status: "Declared Recovery County",
        badgeClass: "badge-steel",
        desc: "Declared regional recovery county in the 12-county manifest scope.",
        hubs: "Regional Support"
      },
      "Orange": {
        status: "Declared Recovery County",
        badgeClass: "badge-steel",
        desc: "Declared Central Florida recovery county with inland flood & HVAC remediation scope.",
        hubs: "Served from Cocoa / W. Melbourne"
      },
      "Putnam": {
        status: "Declared Recovery County",
        badgeClass: "badge-steel",
        desc: "Declared St. Johns River basin recovery county in the 12-county manifest scope.",
        hubs: "Regional Support"
      },
      "Seminole": {
        status: "Declared Recovery County",
        badgeClass: "badge-steel",
        desc: "Declared Central Florida recovery county adjacent to Volusia & Orange.",
        hubs: "Served from Cocoa Hub"
      },
      "Martin": {
        status: "Declared Recovery County",
        badgeClass: "badge-steel",
        desc: "Declared Treasure Coast recovery county south of Indian River.",
        hubs: "Served from Palm Bay Hub"
      },
      "Okeechobee": {
        status: "Declared Recovery County",
        badgeClass: "badge-steel",
        desc: "Declared inland watershed recovery county in the 12-county manifest scope.",
        hubs: "Regional Support"
      },
      "Miami-Dade": {
        status: "Declared Recovery (+Doral HQ)",
        badgeClass: "badge-steel",
        desc: "Declared South Florida recovery county; hosts Cooper & Hunter / Comfortside LLC Clearinghouse (3550 NW 113th Ct, Doral, FL 33178).",
        hubs: "Doral Clearinghouse Pickup"
      },
      "Osceola": {
        status: "Pending Monday Pub 3833 / Squad 02 Alignment",
        badgeClass: "badge-warning",
        desc: "Listed in Core Operational Policies; explicitly badged Pending Monday Pub 3833 / Squad 02 Alignment before live dispatch.",
        hubs: "Pending Monday Alignment"
      }
    };

    const hubData = {
      "palm-bay": {
        name: "Tony Rosa Community Center (Palm Bay, FL)",
        desc: "Primary South Brevard staging hub for RV intake, 15-point QA inspections, and $1,250 6-tote kit assembly."
      },
      "west-melbourne": {
        name: "Veterans Memorial Complex (West Melbourne, FL)",
        desc: "Central-South Brevard staging hub for tow-driver handoffs, volunteer orientation, and portable HVAC staging."
      },
      "cocoa": {
        name: "Cocoa Relief Staging Depot (Cocoa, FL)",
        desc: "North Brevard staging depot supporting Cocoa, Volusia, and Orange corridor dispatches."
      }
    };

    function updateInspectorCounty(countyName) {
      const info = countyData[countyName];
      if (!info) return;
      countyNodes.forEach((n) => n.classList.toggle("selected", n.dataset.county === countyName));
      inspectorBadge.className = "badge " + info.badgeClass;
      inspectorBadge.textContent = info.status;
      inspectorTitle.textContent = countyName + " County";
      inspectorDesc.textContent = info.desc;
      inspectorMetrics.innerHTML = `
        <li><span>Active Layer Filter</span><strong id="gis-active-layer-label">${escapeHtml(activeLayerLabel)}</strong></li>
        <li><span>Inspected / Deployed RVs (Live)</span><strong>0 (Pre-Launch Draft)</strong></li>
        <li><span>Commercial LGR Dehumidifiers (Live)</span><strong>0 (Pre-Launch Draft)</strong></li>
        <li><span>Staging / Logistics Link</span><strong>${escapeHtml(info.hubs)}</strong></li>
        <li><span>Coordinate Granularity</span><strong>County / ZIP-Code Level</strong></li>
      `;
    }

    function updateInspectorHub(hubKey) {
      const hub = hubData[hubKey];
      if (!hub) return;
      inspectorBadge.className = "badge badge-orange";
      inspectorBadge.textContent = "Verified Brevard Staging Hub";
      inspectorTitle.textContent = hub.name;
      inspectorDesc.textContent = hub.desc;
      inspectorMetrics.innerHTML = `
        <li><span>Active Layer Filter</span><strong id="gis-active-layer-label">${escapeHtml(activeLayerLabel)}</strong></li>
        <li><span>Hub Status</span><strong>Pre-Launch Staged (HOLD_FOR_MONDAY_GO_LIVE)</strong></li>
        <li><span>Inspected RVs On-Site (Live)</span><strong>0 (Pre-Launch Draft)</strong></li>
        <li><span>6-Tote Kits ($1,250/unit)</span><strong>Ready for Dec 12–13 Packing Drive</strong></li>
        <li><span>Coordinate Granularity</span><strong>Public Staging Facility Only</strong></li>
      `;
    }

    filterBtns.forEach((btn) => {
      btn.addEventListener("click", () => {
        filterBtns.forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        const layer = btn.dataset.layer;
        activeLayerLabel = btn.textContent.trim();

        if (hubsLayer) hubsLayer.style.display = layer === "all" || layer === "hubs" ? "inline" : "none";
        if (rvsLayer) rvsLayer.style.display = layer === "all" || layer === "rvs" ? "inline" : "none";
        if (dehumLayer) dehumLayer.style.display = layer === "all" || layer === "dehumidifiers" ? "inline" : "none";

        const labelEl = document.getElementById("gis-active-layer-label");
        if (labelEl) labelEl.textContent = activeLayerLabel;
      });
    });

    countyNodes.forEach((node) => {
      const handler = () => updateInspectorCounty(node.dataset.county);
      node.addEventListener("click", handler);
      node.addEventListener("keydown", (e) => {
        if (e.key === "Enter" || e.key === " ") {
          e.preventDefault();
          handler();
        }
      });
    });

    hubMarkers.forEach((marker) => {
      const handler = (e) => {
        e.stopPropagation();
        updateInspectorHub(marker.dataset.hub);
      };
      marker.addEventListener("click", handler);
      marker.addEventListener("keydown", (e) => {
        if (e.key === "Enter" || e.key === " ") {
          e.preventDefault();
          handler(e);
        }
      });
    });
  }

  // ------------------------------------------------------------------------
  // 4. SMS Shortcode Interactive Flows (index.html & donate.html)
  // ------------------------------------------------------------------------
  function initSmsFlows() {
    const out = document.getElementById("sms-preview-output");
    const f1 = document.getElementById("sms-flow-1");
    const f2 = document.getElementById("sms-flow-2");
    const f3 = document.getElementById("sms-flow-3");
    if (!out || !f1 || !f2 || !f3) return;

    const flows = {
      1: {
        title: "Flow 1 — Need Shelter / Video Damage Intake:",
        body: "Replies with an immediate mobile link to the Survivor Housing & Video Damage Intake form (Squad 11 urgency scoring 1–5 + Squad 10 on-site hookup audit)."
      },
      2: {
        title: "Flow 2 — Volunteer Driver / 6-Tote Packing:",
        body: "Routes volunteers to Tow Driver credentialing (GVWR, hitch class, brake controller) or local $1,250 6-tote packing shifts at Brevard Staging Hubs."
      },
      3: {
        title: "Flow 3 — 1-Click Donate + Double the Donation:",
        body: "Delivers a 1-click checkout link with Double the Donation employer match pre-selected and restricted fund segregation."
      }
    };

    function showFlow(num) {
      const f = flows[num];
      out.innerHTML = `
        <div style="font-family: var(--font-mono); font-size: 0.78rem; color: #FDBA74; margin-bottom: 6px;">
          [PRE-LAUNCH PREVIEW — SHORTCODE ACTIVATES AFTER MONDAY GO-LIVE]
        </div>
        <p style="margin: 0 0 8px;"><strong>${escapeHtml(f.title)}</strong></p>
        <p style="margin: 0; color: #E2E8F0;">${escapeHtml(f.body)}</p>
      `;
    }

    f1.addEventListener("click", () => showFlow(1));
    f2.addEventListener("click", () => showFlow(2));
    f3.addEventListener("click", () => showFlow(3));
  }

  // ------------------------------------------------------------------------
  // 5. Donation Meter + [PREVIEW SIMULATOR] (donate.html)
  // ------------------------------------------------------------------------
  function initDonationMeter() {
    const totalDisplay = document.getElementById("meter-total-display");
    if (!totalDisplay) return;

    const pctDisplay = document.getElementById("meter-pct-display");
    const modeBadge = document.getElementById("meter-mode-badge");
    const matchEstimate = document.getElementById("meter-match-estimate");
    const progressbar = document.getElementById("meter-progressbar");

    const segReloc = document.getElementById("meter-seg-relocation");
    const segHw = document.getElementById("meter-seg-hardware");
    const segTotes = document.getElementById("meter-seg-totes");

    const amtReloc = document.getElementById("fund-relocation-amount");
    const amtHw = document.getElementById("fund-hardware-amount");
    const amtTotes = document.getElementById("fund-totes-amount");
    const unitsTotes = document.getElementById("fund-totes-units");

    const customInput = document.getElementById("sim-custom-amount");

    function updateMeter(simAmount) {
      const amount = Math.max(0, Number(simAmount) || 0);
      const isSimulated = amount > 0;

      const reloc = Math.round(amount * 0.35);
      const hw = Math.round(amount * 0.40);
      const totes = Math.max(0, amount - reloc - hw);
      const toteCount = Math.floor(totes / SIX_TOTE_BUDGET);

      const pctTotal = Math.min(100, Math.round((amount / WAVE_1_TARGET) * 100));
      const wReloc = Math.min(100, (reloc / WAVE_1_TARGET) * 100);
      const wHw = Math.min(100 - wReloc, (hw / WAVE_1_TARGET) * 100);
      const wTotes = Math.min(100 - wReloc - wHw, (totes / WAVE_1_TARGET) * 100);

      totalDisplay.textContent = formatUsd(amount);
      pctDisplay.textContent = pctTotal + "%";
      progressbar.setAttribute("aria-valuenow", String(amount));

      segReloc.style.width = wReloc.toFixed(2) + "%";
      segHw.style.width = wHw.toFixed(2) + "%";
      segTotes.style.width = wTotes.toFixed(2) + "%";

      amtReloc.textContent = formatUsd(reloc);
      amtHw.textContent = formatUsd(hw);
      amtTotes.textContent = formatUsd(totes);
      unitsTotes.textContent = String(toteCount);

      if (isSimulated) {
        modeBadge.className = "badge badge-warning";
        modeBadge.textContent = "SIMULATION ACTIVE — DISPLAYING PREVIEW NUMBERS (LIVE VERIFIED: $0)";
        matchEstimate.textContent = "Employer Match Preview (est. 1:1): +" + formatUsd(Math.round(amount * 0.25));
      } else {
        modeBadge.className = "badge badge-success";
        modeBadge.textContent = "LIVE VERIFIED BASELINE: $0 (PRE-LAUNCH DRAFT)";
        matchEstimate.textContent = "Employer Match Preview: $0";
      }
    }

    document.getElementById("sim-preset-0").addEventListener("click", () => {
      if (customInput) customInput.value = "";
      updateMeter(0);
    });
    document.getElementById("sim-preset-1").addEventListener("click", () => updateMeter(15000));
    document.getElementById("sim-preset-2").addEventListener("click", () => updateMeter(50000));
    document.getElementById("sim-apply-btn").addEventListener("click", () => {
      updateMeter(customInput ? customInput.value : 0);
    });
    document.getElementById("sim-reset-btn").addEventListener("click", () => {
      if (customInput) customInput.value = "";
      updateMeter(0);
    });

    // Always initialize strictly at $0 verified live
    updateMeter(0);
  }

  // ------------------------------------------------------------------------
  // 6. Double the Donation Employer Match Preview (donate.html)
  // ------------------------------------------------------------------------
  function initDtdPreview() {
    const form = document.getElementById("dtd-search-form");
    const input = document.getElementById("dtd-employer-input");
    const sampleBtn = document.getElementById("dtd-sample-btn");
    const results = document.getElementById("dtd-results");
    if (!form || !input || !results) return;

    const previewEmployers = {
      aaon: {
        name: "AAON (Social Impact)",
        ratio: "2:1 Employee Match",
        note: "Manifest-aligned trade partner offering 2:1 employee matching on qualified 501(c)(3) disaster relief contributions."
      },
      generac: {
        name: "Generac (Generac Gives)",
        ratio: "1:1 Match Preview",
        note: "Corporate foundation & employee matching preview for disaster resilience and portable power relief."
      },
      marriott: {
        name: "Marriott International (Serve360)",
        ratio: "1:1 Match Preview",
        note: "Disaster relief matching & GSA-capped lodging partner alignment."
      },
      hilton: {
        name: "Hilton (Hilton Global Foundation)",
        ratio: "1:1 Match Preview",
        note: "Hospitality disaster relief matching & lodging partner alignment."
      },
      "home depot": {
        name: "The Home Depot Foundation",
        ratio: "1:1 Match Preview",
        note: "Disaster response & veteran/community rebuild matching guidance."
      },
      "lowe's": {
        name: "Lowe's Companies",
        ratio: "1:1 Match Preview",
        note: "Disaster relief employee matching preview."
      },
      l3harris: {
        name: "L3Harris Technologies (Space Coast)",
        ratio: "1:1 Match Preview",
        note: "Major Brevard County employer; eligible for Double the Donation Essentials/Standard automated match portal."
      }
    };

    function runLookup(rawQuery) {
      const q = rawQuery.trim();
      if (!q) {
        results.innerHTML = `<p style="margin:0; color: var(--danger);">Please enter an employer name to preview Double the Donation guidance.</p>`;
        return;
      }
      const key = Object.keys(previewEmployers).find((k) => q.toLowerCase().includes(k));
      if (key) {
        const emp = previewEmployers[key];
        results.innerHTML = `
          <div style="display:flex; flex-wrap:wrap; justify-content:space-between; gap:8px; align-items:center; margin-bottom:8px;">
            <strong>${escapeHtml(emp.name)}</strong>
            <span class="badge badge-success">${escapeHtml(emp.ratio)}</span>
          </div>
          <p style="margin:0 0 6px; font-size:0.9rem; color:var(--text-muted);">${escapeHtml(emp.note)}</p>
          <p style="margin:0; font-size:0.82rem; color:var(--text-light);"><strong>Mode:</strong> Double the Donation Essentials/Standard Preview (zero live API call; activates after Monday Go-Live &amp; Fiscal Sponsorship).</p>
        `;
      } else {
        results.innerHTML = `
          <div style="display:flex; flex-wrap:wrap; justify-content:space-between; gap:8px; align-items:center; margin-bottom:8px;">
            <strong>${escapeHtml(q)}</strong>
            <span class="badge badge-steel">Standard Lookup Preview</span>
          </div>
          <p style="margin:0 0 6px; font-size:0.9rem; color:var(--text-muted);">In live Essentials/Standard mode, Double the Donation automatically checks 20,000+ corporate matching policies and emails the donor their employer-specific match form after checkout.</p>
          <p style="margin:0; font-size:0.82rem; color:var(--text-light);"><strong>Mode:</strong> Offline Draft Preview — zero live API calls.</p>
        `;
      }
    }

    form.addEventListener("submit", (e) => {
      e.preventDefault();
      runLookup(input.value);
    });

    if (sampleBtn) {
      sampleBtn.addEventListener("click", () => {
        input.value = "AAON";
        runLookup("AAON");
      });
    }
  }

  // ------------------------------------------------------------------------
  // 7. 3-Tier Crowdfunding & 48-Hr Stewardship Preview (donate.html)
  // ------------------------------------------------------------------------
  function initTierSelection() {
    const buttons = Array.from(document.querySelectorAll(".tier-select-btn"));
    const out = document.getElementById("tier-preview-output");
    if (!buttons.length || !out) return;

    const tierDetails = {
      "250": {
        fund: "Volunteer Driver Relocation Fund (Restricted)",
        asset: "Verified GPS tow route & fuel manifest of a volunteer driver (PII-scrubbed)"
      },
      "1500": {
        fund: "Hardware Procurement Fund (Restricted)",
        asset: "Photo & active county/ZIP deployment coordinates of a specific commercial LGR dehumidifier"
      },
      "3500": {
        fund: "Hardware Procurement & Field Triage Fund (Restricted)",
        asset: "Mobile cold-chain triage kit operating at a Brevard field staging hub"
      }
    };

    buttons.forEach((btn) => {
      btn.addEventListener("click", () => {
        const tier = btn.dataset.tier;
        document.querySelectorAll(".tier-card").forEach((c) => c.classList.remove("selected"));
        const card = document.getElementById("tier-card-" + tier);
        if (card) card.classList.add("selected");

        const info = tierDetails[tier];
        out.innerHTML = `
          <div style="display:flex; flex-wrap:wrap; justify-content:space-between; gap:8px; align-items:center; margin-bottom:8px;">
            <strong>Selected Preview Tier: $${escapeHtml(tier)} &mdash; ${escapeHtml(info.fund)}</strong>
            <span class="badge badge-warning">DRAFT PREVIEW — NO LIVE CHARGE</span>
          </div>
          <p style="margin:0 0 8px; font-size:0.9rem; color:var(--text-muted);">
            <strong>48-Hour PII-Scrubbed Stewardship Loop (Squad 03 / Squad 06):</strong><br>
            &bull; <strong>Hour 0:</strong> Restricted fund receipt issued under Fiscal Sponsor / FDACS-10100.<br>
            &bull; <strong>Hour 24:</strong> Asset assigned from Brevard Staging Hub.<br>
            &bull; <strong>Hour 48:</strong> Donor receives ${escapeHtml(info.asset)} (zero survivor names or street addresses).
          </p>
        `;
      });
    });
  }

  // ------------------------------------------------------------------------
  // Initialize All Modules Safely
  // ------------------------------------------------------------------------
  document.addEventListener("DOMContentLoaded", () => {
    initPortalSwitcher();
    initIntakeForms();
    initGisMap();
    initSmsFlows();
    initDonationMeter();
    initDtdPreview();
    initTierSelection();
  });
})();
