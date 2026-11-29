import json
import re
import shutil
import sys
from html.parser import HTMLParser
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple

import pytest
from fastapi.testclient import TestClient

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent
OPERATIONS_DIR = WORKSPACE_ROOT / "operations"
DRAFTS_DIR = OPERATIONS_DIR / "99_DRAFTS_SAMPLES_MOCKUPS"
MANIFEST_PATH = WORKSPACE_ROOT / "antigravity-master-manifest.json"
DASHBOARD_DIR = WORKSPACE_ROOT / "disaster_reactors"

if str(WORKSPACE_ROOT) not in sys.path:
    sys.path.insert(0, str(WORKSPACE_ROOT))


class HTMLStructureParser(HTMLParser):
    """Lightweight stdlib HTML parser that collects tags, links, and structural errors."""

    VOID_TAGS = {
        "area", "base", "br", "col", "embed", "hr", "img", "input",
        "link", "meta", "param", "source", "track", "wbr",
    }

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.tags: List[str] = []
        self.links: List[Tuple[str, str]] = []  # (attr_name, value)
        self.text_chunks: List[str] = []
        self.title: str = ""
        self._in_title = False

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        tag_lower = tag.lower()
        self.tags.append(tag_lower)
        if tag_lower == "title":
            self._in_title = True
        for k, v in attrs:
            if v is None:
                continue
            k_lower = k.lower()
            if k_lower in ("href", "src"):
                self.links.append((k_lower, v.strip()))

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "title":
            self._in_title = False

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title += data
        self.text_chunks.append(data)


def parse_html_file(html_path: Path) -> HTMLStructureParser:
    content = html_path.read_text(encoding="utf-8")
    parser = HTMLStructureParser()
    parser.feed(content)
    parser.close()
    return parser


def find_broken_local_links(html_path: Path) -> List[str]:
    """Return any local href/src targets in html_path that do not exist on disk."""
    parser = parse_html_file(html_path)
    broken: List[str] = []
    ignore_prefixes = (
        "http://", "https://", "mailto:", "tel:", "sms:", "#",
        "data:", "javascript:", "blob:", "//",
    )
    for attr, target in parser.links:
        if not target or target.startswith(ignore_prefixes):
            continue
        # Strip query/fragment
        clean_target = target.split("#", 1)[0].split("?", 1)[0].strip()
        if not clean_target:
            continue
        # Skip template placeholders like ${...} or {{...}}
        if "${" in clean_target or "{{" in clean_target:
            continue
        resolved = (html_path.parent / clean_target).resolve()
        if not resolved.exists():
            broken.append(f"{html_path.name}: {attr}={target!r} -> {resolved}")
    return broken


def collect_directory_text(
    directory: Path,
    extensions: Tuple[str, ...] = (".md", ".html", ".htm", ".txt", ".js", ".css", ".json"),
) -> str:
    """Concatenate text of all matching files under directory."""
    if not directory.exists():
        return ""
    parts: List[str] = []
    for p in sorted(directory.rglob("*")):
        if p.is_file() and p.suffix.lower() in extensions:
            parts.append(p.read_text(encoding="utf-8", errors="replace"))
    return "\n".join(parts)


def collect_files(
    directory: Path,
    extensions: Tuple[str, ...] = (".md", ".html", ".htm", ".txt", ".js", ".css", ".json"),
) -> List[Path]:
    if not directory.exists():
        return []
    return [
        p for p in sorted(directory.rglob("*"))
        if p.is_file() and p.suffix.lower() in extensions
    ]


# PII & typo regexes
SSN_RE = re.compile(r"\b(?!000|666|9\d\d)\d{3}-(?!00)\d{2}-(?!0000)\d{4}\b")
FAKE_555_PHONE_RE = re.compile(r"(?:\(\d{3}\)\s*|\b\d{3}[-.\s])555[-.\s]\d{4}\b|\b555-\d{4}\b")
TYPO_17_PT_RE = re.compile(r"\b17[\s-]*(?:point|pt)\b", re.IGNORECASE)


def scan_for_pii(text: str) -> List[str]:
    """Return list of PII leak descriptions found in text."""
    findings: List[str] = []
    for m in SSN_RE.finditer(text):
        findings.append(f"SSN-like pattern: {m.group(0)}")
    for m in FAKE_555_PHONE_RE.finditer(text):
        findings.append(f"555-placeholder phone: {m.group(0)}")
    return findings


def find_17_point_typos(directory: Path) -> List[str]:
    """Scan all text files in directory for '17-point' / '17-pt' typos."""
    hits: List[str] = []
    for fpath in collect_files(directory):
        text = fpath.read_text(encoding="utf-8", errors="replace")
        for m in TYPO_17_PT_RE.finditer(text):
            hits.append(f"{fpath.relative_to(directory)}: {m.group(0)!r}")
    return hits


@pytest.fixture(scope="session")
def manifest() -> Dict:
    return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))


@pytest.fixture(scope="session")
def workspace_root() -> Path:
    return WORKSPACE_ROOT


@pytest.fixture(scope="session")
def operations_dir() -> Path:
    return OPERATIONS_DIR


@pytest.fixture(scope="session")
def drafts_dir() -> Path:
    return DRAFTS_DIR


@pytest.fixture()
def isolated_client(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> TestClient:
    """Provide a FastAPI TestClient completely isolated from production DB, uploads, and squad packs."""
    import disaster_reactors.main as main_mod

    temp_db = tmp_path / "disaster_reactors.db"
    prod_db = WORKSPACE_ROOT / "disaster_reactors.db"
    if prod_db.exists():
        shutil.copy2(prod_db, temp_db)

    temp_upload_dir = tmp_path / "uploads" / "videos"
    temp_upload_dir.mkdir(parents=True, exist_ok=True)

    for pack_file in WORKSPACE_ROOT.glob("squad_*.md"):
        shutil.copy2(pack_file, tmp_path / pack_file.name)

    playbooks_src = OPERATIONS_DIR / "03_SQUAD_PLAYBOOKS"
    if playbooks_src.exists():
        playbooks_dst = tmp_path / "operations" / "03_SQUAD_PLAYBOOKS"
        playbooks_dst.mkdir(parents=True, exist_ok=True)
        for pack_file in playbooks_src.glob("squad_*.md"):
            shutil.copy2(pack_file, playbooks_dst / pack_file.name)

    monkeypatch.setattr(main_mod, "BASE_DIR", tmp_path)
    monkeypatch.setattr(main_mod, "DB_PATH", temp_db)
    monkeypatch.setattr(main_mod, "UPLOAD_DIR", temp_upload_dir)

    main_mod.init_db()

    with TestClient(main_mod.app) as client:
        yield client
