#!/usr/bin/env python3
"""Taste of home: one recipe line, one trick.

Writes exactly one line to /output/entry.txt (OUTPUT_DIR overrides the
directory for local testing). Nothing else is written anywhere.
"""
import os

ENTRY = (
    "Ibu Ratna's ayam goreng lengkuas — simmer 25 minutes in coconut "
    "water, 100g grated galangal, fry till skin crackles, showered in "
    "golden crumbs; we fight over the crumbs, chicken's garnish."
)


def main() -> None:
    # Gate: /output/entry.txt is UTF-8 text of 1 to 200 characters,
    # not only white space. Assert with the trailing newline included.
    assert ENTRY.strip() and "\n" not in ENTRY
    assert 1 <= len(ENTRY) + 1 <= 200, f"entry is {len(ENTRY)} chars, gate is 1-200"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
