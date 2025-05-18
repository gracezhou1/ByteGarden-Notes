#!/usr/bin/env python3
from bgarden import storage

EXAMPLES = [
    ("Reading List", "Stuff to read later", ["inbox", "reading"]),
    ("CLI Ideas", "Tiny features to add soon", ["ideas"]),
]

def main():
    for t, b, tags in EXAMPLES:
        storage.save_note(t, b, tags)

if __name__ == "__main__":
    main()

