from pathlib import Path
from .storage import list_notes, NOTES_DIR


def build_index_md(out: Path) -> Path:
    items = list_notes()
    lines = ["# ByteGarden Index", ""]
    for it in items:
        rel = it["file"].replace(str(NOTES_DIR) + "/", "notes/")
        lines.append(f"- {it['title']} ({it['tags']}) — {rel}")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out

