import os
import re
import time
from pathlib import Path
from typing import List, Dict, Optional

ROOT = Path(__file__).resolve().parent.parent
NOTES_DIR = ROOT / "notes"


def ensure_dirs() -> None:
    NOTES_DIR.mkdir(parents=True, exist_ok=True)


def slugify(title: str) -> str:
    s = re.sub(r"\s+", "-", title.strip().lower())
    s = re.sub(r"[^a-z0-9\-]", "", s)
    s = re.sub(r"-+", "-", s).strip("-")
    return s or f"note-{int(time.time())}"


def save_note(title: str, body: str, tags: Optional[List[str]] = None) -> Path:
    ensure_dirs()
    slug = slugify(title)
    ts = int(time.time())
    fname = f"{ts}-{slug}.md"
    path = NOTES_DIR / fname
    header = [f"# {title}", "", f"tags: {','.join(tags or [])}", f"slug: {slug}", ""]
    path.write_text("\n".join(header + [body]) , encoding="utf-8")
    return path


def parse_note(path: Path) -> Dict[str, str]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    title = lines[0][2:].strip() if lines and lines[0].startswith("# ") else path.stem
    tag_line = next((l for l in lines[:5] if l.startswith("tags:")), "tags:")
    tags = [t for t in tag_line.split(":", 1)[1].split(",") if t]
    return {
        "title": title,
        "tags": ",".join(tags),
        "file": str(path.relative_to(ROOT)),
    }


def list_notes(tag: Optional[str] = None) -> List[Dict[str, str]]:
    ensure_dirs()
    items: List[Dict[str, str]] = []
    for p in sorted(NOTES_DIR.glob("*.md")):
        meta = parse_note(p)
        if tag:
            tset = set([t.strip() for t in meta.get("tags", "").split(",") if t.strip()])
            if tag not in tset:
                continue
        items.append(meta)
    return items
