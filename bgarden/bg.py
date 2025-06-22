import argparse
from . import storage
from . import index


def cmd_add(args: argparse.Namespace) -> None:
    tags = [t.strip() for t in (args.tags or "").split(",") if t.strip()]
    storage.save_note(args.title, args.body or "", tags)


def cmd_list(args: argparse.Namespace) -> None:
    items = storage.list_notes(args.tag)
    for it in items:
        print(f"- {it['title']} [{it['tags']}] -> {it['file']}")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="bgarden", description="ByteGarden Notes CLI")
    sub = p.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("add", help="add a new note")
    a.add_argument("title", help="note title")
    a.add_argument("--tags", help="comma-separated tags")
    a.add_argument("--body", help="note body text")
    a.set_defaults(func=cmd_add)

    l = sub.add_parser("list", help="list notes")
    l.add_argument("--tag", help="filter by tag")
    l.set_defaults(func=cmd_list)

    i = sub.add_parser("index", help="export index.md")
    i.set_defaults(func=lambda _: print(index.build_index_md(storage.ROOT / "index.md")))

    return p


def main() -> None:
    p = build_parser()
    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
