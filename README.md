# ByteGarden Notes

A tiny, solo-friendly note garden. Keep short notes as plain text files, and use a lightweight CLI to add and list notes. No runtime requirements beyond Python.

## Goals
- Simple: notes are just files under `notes/`.
- Practical: quick add, list, and basic search.
- Extensible: small Python package `bgarden/` for future tweaks.

## Quick Start
- Add a note: `python bgarden/bg.py add "Title" --tags t1,t2`
- List notes: `python bgarden/bg.py list --tag t1`

## Notes Format
- File name: `<epoch>-<slug>.md`
- First line: `# Title`
- Optional headers within first lines: `tags: a,b` and `slug: <slug>`

This repo grows iteratively like a personal project; expect small, focused commits.
