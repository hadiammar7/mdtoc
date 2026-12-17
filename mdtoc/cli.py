"""Command-line interface for mdtoc."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .core import build_toc, insert_toc


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="mdtoc",
        description="Generate a table of contents for a Markdown file.",
    )
    parser.add_argument("file", type=Path, help="Markdown file to read")
    parser.add_argument("--min", type=int, default=2, dest="min_level",
                        help="smallest heading level to include (default: 2)")
    parser.add_argument("--max", type=int, default=6, dest="max_level",
                        help="largest heading level to include (default: 6)")
    parser.add_argument("-i", "--in-place", action="store_true",
                        help="write the TOC between <!-- toc --> and <!-- tocstop --> markers")
    args = parser.parse_args(argv)

    if not args.file.is_file():
        print(f"mdtoc: no such file: {args.file}", file=sys.stderr)
        return 1

    text = args.file.read_text(encoding="utf-8")
    if args.in_place:
        updated = insert_toc(text, args.min_level, args.max_level)
        if updated == text:
            print("mdtoc: no toc markers found, nothing changed", file=sys.stderr)
            return 1
        args.file.write_text(updated, encoding="utf-8")
    else:
        print(build_toc(text, args.min_level, args.max_level))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
