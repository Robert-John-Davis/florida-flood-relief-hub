import json
import mimetypes
import os
import sqlite3
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Optional

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

APP_DIR = Path(__file__).resolve().parent
BASE_DIR = APP_DIR.parent
STATIC_DIR = APP_DIR / "static"
UPLOAD_DIR = BASE_DIR / "uploads" / "videos"
DB_PATH = BASE_DIR / "disaster_reactors.db"

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
STATIC_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_PACKS = {
    "squad_02_b2b_outreach_pack.md": {
        "title": "Squad 02 — B2B Outreach & Hardware Pack",
        "squad": "squad_02_b2b_partnerships",
        "description": "Cooper & Hunter clearinghouse, Generac/AAON trade outreach, GSA-capped lodging & fuel sponsors.",
    },
    "squad_04_social_media_launch_pack.md": {
        "title": "Squad 04 — Social Media Launch Pack",
        "squad": "squad_04_social_media_content",
        "description": "30s/60s video reel pipeline, brand palette, daily cadence, and PII-scrubbed appeal scripts.",
    },
    "squad_13_merch_fleet_branding_pack.md": {
        "title": "Squad 13 — Merch & Fleet Branding Pack",
        "squad": "squad_13_merch_mobile_engagement",
        "description": "Rear RV QR banners, co-branded vehicle decals, merch fund rules, and 727727 SMS flows.",
    },
    "squad_07_survivor_occupancy_license_agreement.md": {
        "title": "Squad 07 — Temporary Survivor Occupancy License & Care Agreement",
        "squad": "squad_07_legal_compliance_data_security",
        "description": "Revocable emergency occupancy license, property owner consent, DBPR boundary, and 15-point key release.",
    },
}

ALLOWED_VIDEO_EXTS = {".mp4", ".mov", ".webm"}
ALLOWED_PHOTO_EXTS = {".jpg", ".jpeg", ".png", ".webp"}

app = FastAPI(
    title="Disaster Reactors — Central Coordinator Hub",
    version="2.4.0",
    description="Live Video Intake, Asset & Prompt Editor, and Squad Task Hub for Florida Flood Relief Initiative",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_db() -> sqlite3.Connection:
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS submissions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tracking_code TEXT NOT NULL,
            name TEXT NOT NULL,
            phone TEXT NOT NULL,
            address TEXT NOT NULL,
            county TEXT NOT NULL DEFAULT 'Brevard',
            submitter_category TEXT NOT NULL DEFAULT 'Displaced Homeowner',
            urgency_score INTEGER NOT NULL DEFAULT 3,
            damage_details TEXT NOT NULL,
            video_filename TEXT,
            video_original_name TEXT,
            photo_filenames TEXT DEFAULT '[]',
            status TEXT NOT NULL DEFAULT 'Pending Review',
            coordinator_notes TEXT DEFAULT '',
            created_at TEXT NOT NULL
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS suggestions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            squad_tag TEXT NOT NULL,
            priority TEXT NOT NULL DEFAULT 'Normal',
            status TEXT NOT NULL DEFAULT 'Open',
            author TEXT NOT NULL DEFAULT 'Central Coordinator',
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS rv_inspections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            camper_number TEXT NOT NULL,
            asset_number TEXT DEFAULT '',
            disposition TEXT NOT NULL,
            loan_start TEXT DEFAULT '',
            loan_end TEXT DEFAULT '',
            loan_days TEXT DEFAULT '',
            owner_name TEXT NOT NULL,
            owner_phone TEXT DEFAULT '',
            owner_email TEXT DEFAULT '',
            owner_address TEXT DEFAULT '',
            rv_year TEXT DEFAULT '',
            rv_make TEXT DEFAULT '',
            rv_model TEXT DEFAULT '',
            plate TEXT DEFAULT '',
            plate_state TEXT DEFAULT '',
            tag_exp TEXT DEFAULT '',
            vin TEXT DEFAULT '',
            serial_no TEXT DEFAULT '',
            dimensions TEXT DEFAULT '',
            electrical_service TEXT DEFAULT '30A',
            door_location TEXT DEFAULT 'Curb Side',
            slideout_location TEXT DEFAULT 'None',
            inspector_name TEXT DEFAULT '',
            staging_hub TEXT DEFAULT '',
            checklist_json TEXT NOT NULL,
            qa_signoff TEXT NOT NULL DEFAULT 'Hold for Repair',
            defect_summary TEXT DEFAULT '',
            created_at TEXT NOT NULL
        )
        """
    )
    conn.commit()

    # Seed initial operational suggestions if table is empty
    count = cur.execute("SELECT COUNT(*) FROM suggestions").fetchone()[0]
    if count == 0:
        now = datetime.now(timezone.utc).isoformat()
        seeds = [
            (
                "Verify Palm Bay & West Melbourne Staging Hub RV Hookups",
                "Confirm 30A/50A power pedestals and water/sewer access at Tony Rosa Community Center before dispatching Track B bailment units.",
                "squad_01_logistics_supply_chain",
                "Critical",
                "In Progress",
                "Robert Davis",
                now,
                now,
            ),
            (
                "Schedule Doral Dock-to-Truck Pickup for LGR Dehumidifiers",
                "Coordinate Cooper & Hunter clearinghouse pickup at 3550 NW 113th Ct, Doral, FL 33178 for Score 4 mold-risk homes.",
                "squad_02_b2b_partnerships",
                "High",
                "Open",
                "Central Coordinator",
                now,
                now,
            ),
            (
                "Deploy 727727 SMS Shortcode QR Magnets on First 5 Tow Vehicles",
                "Print rear RV banners ('Sponsor My Fuel to Florida') linking directly to the $250 tier and Survivor Intake form.",
                "squad_13_merch_mobile_engagement",
                "Normal",
                "Open",
                "Central Coordinator",
                now,
                now,
            ),
        ]
        cur.executemany(
            """
            INSERT INTO suggestions (title, content, squad_tag, priority, status, author, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            seeds,
        )
        conn.commit()
    conn.close()


init_db()


class SubmissionUpdate(BaseModel):
    status: Optional[str] = None
    urgency_score: Optional[int] = None
    coordinator_notes: Optional[str] = None


class PackUpdate(BaseModel):
    content: str


class SuggestionCreate(BaseModel):
    title: str
    content: str
    squad_tag: str
    priority: str = "Normal"
    author: str = "Central Coordinator"


class SuggestionUpdate(BaseModel):
    status: Optional[str] = None
    priority: Optional[str] = None
    squad_tag: Optional[str] = None


@app.get("/", response_class=HTMLResponse)
async def serve_dashboard():
    index_file = STATIC_DIR / "index.html"
    if not index_file.exists():
        raise HTTPException(status_code=404, detail="Dashboard UI not found")
    return HTMLResponse(index_file.read_text(encoding="utf-8"))


@app.get("/api/health")
async def health():
    conn = get_db()
    total_subs = conn.execute("SELECT COUNT(*) FROM submissions").fetchone()[0]
    critical_subs = conn.execute(
        "SELECT COUNT(*) FROM submissions WHERE urgency_score >= 4 AND status != 'Resolved'"
    ).fetchone()[0]
    open_suggestions = conn.execute(
        "SELECT COUNT(*) FROM suggestions WHERE status IN ('Open', 'In Progress')"
    ).fetchone()[0]
    conn.close()

    video_files = list(UPLOAD_DIR.glob("*"))
    total_bytes = sum(f.stat().st_size for f in video_files if f.is_file())
    return {
        "status": "online",
        "project": "Disaster Reactors — Florida Flood Relief Initiative",
        "version": "2.4.0",
        "db_path": str(DB_PATH),
        "upload_dir": str(UPLOAD_DIR),
        "stats": {
            "total_submissions": total_subs,
            "critical_active": critical_subs,
            "open_suggestions": open_suggestions,
            "stored_media_files": len(video_files),
            "stored_media_mb": round(total_bytes / (1024 * 1024), 2),
        },
    }


@app.post("/api/intake")
async def create_intake(
    name: str = Form(...),
    phone: str = Form(...),
    address: str = Form(...),
    county: str = Form("Brevard"),
    submitter_category: str = Form("Displaced Homeowner"),
    urgency_score: int = Form(3),
    damage_details: str = Form(...),
    video: Optional[UploadFile] = File(None),
    photos: List[UploadFile] = File(default=[]),
):
    if not name.strip() or not phone.strip() or not address.strip() or not damage_details.strip():
        raise HTTPException(
            status_code=400,
            detail="name, phone, address, and damage_details must not be empty or whitespace-only",
        )
    if urgency_score < 1 or urgency_score > 5:
        raise HTTPException(status_code=400, detail="urgency_score must be between 1 and 5")

    saved_video_name = None
    video_original_name = None
    pending_video_write = None

    if video and video.filename:
        ext = Path(video.filename).suffix.lower()
        if ext not in ALLOWED_VIDEO_EXTS:
            raise HTTPException(
                status_code=400,
                detail=f"Unsupported video format '{ext}'. Allowed: {', '.join(sorted(ALLOWED_VIDEO_EXTS))}",
            )
        content = await video.read()
        if len(content) == 0:
            raise HTTPException(status_code=400, detail="Uploaded video file is empty")
        safe_name = f"vid_{datetime.now(timezone.utc).strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:8]}{ext}"
        pending_video_write = (safe_name, video.filename, content)

    pending_photo_writes = []
    for photo in photos:
        if not photo or not photo.filename:
            continue
        p_ext = Path(photo.filename).suffix.lower()
        if p_ext not in ALLOWED_PHOTO_EXTS:
            raise HTTPException(
                status_code=400,
                detail=f"Unsupported photo format '{p_ext}'. Allowed: {', '.join(sorted(ALLOWED_PHOTO_EXTS))}",
            )
        p_bytes = await photo.read()
        if len(p_bytes) > 0:
            p_name = f"img_{datetime.now(timezone.utc).strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:8]}{p_ext}"
            pending_photo_writes.append((p_name, p_bytes))

    written_paths = []
    saved_photos = []
    try:
        if pending_video_write:
            v_name, v_orig, v_bytes = pending_video_write
            v_dest = UPLOAD_DIR / v_name
            v_dest.write_bytes(v_bytes)
            written_paths.append(v_dest)
            saved_video_name = v_name
            video_original_name = v_orig

        for p_name, p_bytes in pending_photo_writes:
            p_dest = UPLOAD_DIR / p_name
            p_dest.write_bytes(p_bytes)
            written_paths.append(p_dest)
            saved_photos.append(p_name)
    except Exception:
        for wp in written_paths:
            if wp.exists():
                wp.unlink()
        raise

    tracking_code = f"DR-{uuid.uuid4().hex[:6].upper()}"
    created_at = datetime.now(timezone.utc).isoformat()

    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO submissions (
            tracking_code, name, phone, address, county, submitter_category,
            urgency_score, damage_details, video_filename, video_original_name,
            photo_filenames, status, coordinator_notes, created_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'Pending Review', '', ?)
        """,
        (
            tracking_code,
            name.strip(),
            phone.strip(),
            address.strip(),
            county.strip(),
            submitter_category.strip(),
            urgency_score,
            damage_details.strip(),
            saved_video_name,
            video_original_name,
            json.dumps(saved_photos),
            created_at,
        ),
    )
    sub_id = cur.lastrowid
    conn.commit()
    row = conn.execute("SELECT * FROM submissions WHERE id = ?", (sub_id,)).fetchone()
    conn.close()

    return {"ok": True, "submission": serialize_submission(row)}


def serialize_submission(row: sqlite3.Row) -> dict:
    d = dict(row)
    try:
        photos = json.loads(d.get("photo_filenames") or "[]")
    except json.JSONDecodeError:
        photos = []
    d["photos"] = photos
    d["video_url"] = f"/media/{d['video_filename']}" if d.get("video_filename") else None
    d["photo_urls"] = [f"/media/{p}" for p in photos]
    return d


@app.get("/api/submissions")
async def list_submissions(status: Optional[str] = None, min_urgency: Optional[int] = None):
    conn = get_db()
    query = "SELECT * FROM submissions WHERE 1=1"
    params = []
    if status and status != "All":
        query += " AND status = ?"
        params.append(status)
    if min_urgency is not None:
        query += " AND urgency_score >= ?"
        params.append(min_urgency)
    query += " ORDER BY urgency_score DESC, id DESC"
    rows = conn.execute(query, params).fetchall()
    conn.close()
    return {"submissions": [serialize_submission(r) for r in rows]}


@app.patch("/api/submissions/{sub_id}")
async def update_submission(sub_id: int, payload: SubmissionUpdate):
    if payload.urgency_score is not None and (payload.urgency_score < 1 or payload.urgency_score > 5):
        raise HTTPException(status_code=400, detail="urgency_score must be between 1 and 5")
    conn = get_db()
    existing = conn.execute("SELECT * FROM submissions WHERE id = ?", (sub_id,)).fetchone()
    if not existing:
        conn.close()
        raise HTTPException(status_code=404, detail="Submission not found")

    new_status = payload.status if payload.status is not None else existing["status"]
    new_urgency = payload.urgency_score if payload.urgency_score is not None else existing["urgency_score"]
    new_notes = payload.coordinator_notes if payload.coordinator_notes is not None else existing["coordinator_notes"]

    conn.execute(
        "UPDATE submissions SET status = ?, urgency_score = ?, coordinator_notes = ? WHERE id = ?",
        (new_status, new_urgency, new_notes, sub_id),
    )
    conn.commit()
    updated = conn.execute("SELECT * FROM submissions WHERE id = ?", (sub_id,)).fetchone()
    conn.close()
    return {"ok": True, "submission": serialize_submission(updated)}


@app.delete("/api/submissions/{sub_id}")
async def delete_submission(sub_id: int):
    conn = get_db()
    existing = conn.execute("SELECT * FROM submissions WHERE id = ?", (sub_id,)).fetchone()
    if not existing:
        conn.close()
        raise HTTPException(status_code=404, detail="Submission not found")
    if existing["video_filename"]:
        vp = UPLOAD_DIR / existing["video_filename"]
        if vp.exists():
            vp.unlink()
    try:
        for p in json.loads(existing["photo_filenames"] or "[]"):
            pp = UPLOAD_DIR / p
            if pp.exists():
                pp.unlink()
    except Exception:
        pass
    conn.execute("DELETE FROM submissions WHERE id = ?", (sub_id,))
    conn.commit()
    conn.close()
    return {"ok": True}


@app.get("/media/{filename}")
async def serve_media(filename: str):
    if "/" in filename or "\\" in filename or ".." in filename:
        raise HTTPException(status_code=400, detail="Invalid filename")
    file_path = UPLOAD_DIR / filename
    if not file_path.exists() or not file_path.is_file():
        raise HTTPException(status_code=404, detail="Media file not found")
    media_type, _ = mimetypes.guess_type(str(file_path))
    if file_path.suffix.lower() == ".mov":
        media_type = "video/quicktime"
    elif file_path.suffix.lower() == ".webm":
        media_type = "video/webm"
    elif file_path.suffix.lower() == ".mp4":
        media_type = "video/mp4"
    return FileResponse(path=str(file_path), media_type=media_type or "application/octet-stream")


def _resolve_pack_path(pack_name: str) -> Path:
    playbook_path = BASE_DIR / "operations" / "03_SQUAD_PLAYBOOKS" / pack_name
    if playbook_path.exists():
        return playbook_path
    return BASE_DIR / pack_name


@app.get("/api/packs")
async def list_packs():
    packs = []
    for fname, meta in ALLOWED_PACKS.items():
        fpath = _resolve_pack_path(fname)
        exists = fpath.exists()
        stat = fpath.stat() if exists else None
        packs.append(
            {
                "filename": fname,
                "title": meta["title"],
                "squad": meta["squad"],
                "description": meta["description"],
                "exists": exists,
                "size_bytes": stat.st_size if stat else 0,
                "modified_at": datetime.fromtimestamp(stat.st_mtime, tz=timezone.utc).isoformat()
                if stat
                else None,
            }
        )
    return {"packs": packs}


@app.get("/api/packs/{pack_name}")
async def get_pack(pack_name: str):
    if pack_name not in ALLOWED_PACKS:
        raise HTTPException(status_code=404, detail="Pack file not found or not editable")
    fpath = _resolve_pack_path(pack_name)
    if not fpath.exists():
        raise HTTPException(status_code=404, detail=f"{pack_name} does not exist on disk")
    stat = fpath.stat()
    return {
        "filename": pack_name,
        "meta": ALLOWED_PACKS[pack_name],
        "content": fpath.read_text(encoding="utf-8"),
        "modified_at": datetime.fromtimestamp(stat.st_mtime, tz=timezone.utc).isoformat(),
    }


@app.put("/api/packs/{pack_name}")
async def save_pack(pack_name: str, payload: PackUpdate):
    if pack_name not in ALLOWED_PACKS:
        raise HTTPException(status_code=404, detail="Pack file not found or not editable")
    if not payload.content or not payload.content.strip():
        raise HTTPException(status_code=400, detail="Pack content must not be empty or whitespace-only")
    fpath = _resolve_pack_path(pack_name)
    fpath.write_text(payload.content, encoding="utf-8")
    stat = fpath.stat()
    return {
        "ok": True,
        "filename": pack_name,
        "size_bytes": stat.st_size,
        "modified_at": datetime.fromtimestamp(stat.st_mtime, tz=timezone.utc).isoformat(),
    }


@app.get("/api/suggestions")
async def list_suggestions(squad_tag: Optional[str] = None, status: Optional[str] = None):
    conn = get_db()
    query = "SELECT * FROM suggestions WHERE 1=1"
    params = []
    if squad_tag and squad_tag != "All":
        query += " AND squad_tag = ?"
        params.append(squad_tag)
    if status and status != "All":
        query += " AND status = ?"
        params.append(status)
    query += " ORDER BY id DESC"
    rows = conn.execute(query, params).fetchall()
    conn.close()
    return {"suggestions": [dict(r) for r in rows]}


@app.post("/api/suggestions")
async def create_suggestion(payload: SuggestionCreate):
    if not payload.title.strip() or not payload.content.strip() or not payload.squad_tag.strip():
        raise HTTPException(status_code=400, detail="Title, content, and squad_tag are required")
    now = datetime.now(timezone.utc).isoformat()
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO suggestions (title, content, squad_tag, priority, status, author, created_at, updated_at)
        VALUES (?, ?, ?, ?, 'Open', ?, ?, ?)
        """,
        (
            payload.title.strip(),
            payload.content.strip(),
            payload.squad_tag.strip(),
            payload.priority.strip(),
            payload.author.strip() or "Central Coordinator",
            now,
            now,
        ),
    )
    new_id = cur.lastrowid
    conn.commit()
    row = conn.execute("SELECT * FROM suggestions WHERE id = ?", (new_id,)).fetchone()
    conn.close()
    return {"ok": True, "suggestion": dict(row)}


@app.patch("/api/suggestions/{sug_id}")
async def update_suggestion(sug_id: int, payload: SuggestionUpdate):
    conn = get_db()
    existing = conn.execute("SELECT * FROM suggestions WHERE id = ?", (sug_id,)).fetchone()
    if not existing:
        conn.close()
        raise HTTPException(status_code=404, detail="Suggestion not found")
    new_status = payload.status if payload.status is not None else existing["status"]
    new_priority = payload.priority if payload.priority is not None else existing["priority"]
    new_squad = payload.squad_tag if payload.squad_tag is not None else existing["squad_tag"]
    now = datetime.now(timezone.utc).isoformat()
    conn.execute(
        "UPDATE suggestions SET status = ?, priority = ?, squad_tag = ?, updated_at = ? WHERE id = ?",
        (new_status, new_priority, new_squad, now, sug_id),
    )
    conn.commit()
    row = conn.execute("SELECT * FROM suggestions WHERE id = ?", (sug_id,)).fetchone()
    conn.close()
    return {"ok": True, "suggestion": dict(row)}


@app.delete("/api/suggestions/{sug_id}")
async def delete_suggestion(sug_id: int):
    conn = get_db()
    existing = conn.execute("SELECT * FROM suggestions WHERE id = ?", (sug_id,)).fetchone()
    if not existing:
        conn.close()
        raise HTTPException(status_code=404, detail="Suggestion not found")
    conn.execute("DELETE FROM suggestions WHERE id = ?", (sug_id,))
    conn.commit()
    conn.close()
    return {"ok": True}


class RVInspectionCreate(BaseModel):
    camper_number: str
    asset_number: str = ""
    disposition: str = "Loaned (Track B)"
    loan_start: str = ""
    loan_end: str = ""
    loan_days: str = ""
    owner_name: str
    owner_phone: str = ""
    owner_email: str = ""
    owner_address: str = ""
    rv_year: str = ""
    rv_make: str = ""
    rv_model: str = ""
    plate: str = ""
    plate_state: str = ""
    tag_exp: str = ""
    vin: str = ""
    serial_no: str = ""
    dimensions: str = ""
    electrical_service: str = "30A"
    door_location: str = "Curb Side"
    slideout_location: str = "None"
    inspector_name: str = ""
    staging_hub: str = ""
    checklist: list = []
    qa_signoff: str = "Hold for Repair"
    defect_summary: str = ""


@app.get("/api/inspections")
async def list_inspections():
    conn = get_db()
    rows = conn.execute("SELECT * FROM rv_inspections ORDER BY id DESC").fetchall()
    conn.close()
    result = []
    for r in rows:
        d = dict(r)
        try:
            d["checklist"] = json.loads(d.get("checklist_json") or "[]")
        except json.JSONDecodeError:
            d["checklist"] = []
        result.append(d)
    return {"inspections": result}


@app.post("/api/inspections")
async def create_inspection(payload: RVInspectionCreate):
    if not payload.camper_number.strip() or not payload.owner_name.strip():
        raise HTTPException(status_code=400, detail="Camper # and Owner Name are required")
    now = datetime.now(timezone.utc).isoformat()
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO rv_inspections (
            camper_number, asset_number, disposition, loan_start, loan_end, loan_days,
            owner_name, owner_phone, owner_email, owner_address,
            rv_year, rv_make, rv_model, plate, plate_state, tag_exp, vin, serial_no,
            dimensions, electrical_service, door_location, slideout_location,
            inspector_name, staging_hub, checklist_json, qa_signoff, defect_summary, created_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            payload.camper_number.strip(),
            payload.asset_number.strip(),
            payload.disposition.strip(),
            payload.loan_start.strip(),
            payload.loan_end.strip(),
            payload.loan_days.strip(),
            payload.owner_name.strip(),
            payload.owner_phone.strip(),
            payload.owner_email.strip(),
            payload.owner_address.strip(),
            payload.rv_year.strip(),
            payload.rv_make.strip(),
            payload.rv_model.strip(),
            payload.plate.strip(),
            payload.plate_state.strip(),
            payload.tag_exp.strip(),
            payload.vin.strip(),
            payload.serial_no.strip(),
            payload.dimensions.strip(),
            payload.electrical_service.strip(),
            payload.door_location.strip(),
            payload.slideout_location.strip(),
            payload.inspector_name.strip(),
            payload.staging_hub.strip(),
            json.dumps(payload.checklist),
            payload.qa_signoff.strip(),
            payload.defect_summary.strip(),
            now,
        ),
    )
    new_id = cur.lastrowid
    conn.commit()
    row = conn.execute("SELECT * FROM rv_inspections WHERE id = ?", (new_id,)).fetchone()
    conn.close()
    d = dict(row)
    d["checklist"] = payload.checklist
    return {"ok": True, "inspection": d}


@app.delete("/api/inspections/{insp_id}")
async def delete_inspection(insp_id: int):
    conn = get_db()
    existing = conn.execute("SELECT id FROM rv_inspections WHERE id = ?", (insp_id,)).fetchone()
    if not existing:
        conn.close()
        raise HTTPException(status_code=404, detail="Inspection not found")
    conn.execute("DELETE FROM rv_inspections WHERE id = ?", (insp_id,))
    conn.commit()
    conn.close()
    return {"ok": True}

