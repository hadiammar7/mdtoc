"""Core logic for building and inserting a Markdown table of contents."""

from __future__ import annotations

import re
from dataclasses import dataclass

START_MARKER = "<!-- toc -->"
END_MARKER = "<!-- tocstop -->"

_HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
_FENCE = re.compile(r"^(```|~~~)")


@dataclass
class Heading:
    level: int
    text: str
    anchor: str


def slugify(text: str) -> str:
    """Turn heading text into a GitHub-style anchor."""
    text = re.sub(r"`([^`]*)`", r"\1", text)          # inline code
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)  # links
    text = text.strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def find_headings(markdown: str, min_level: int = 2, max_level: int = 6) -> list[Heading]:
    """Return headings in the document, skipping fenced code blocks."""
    headings: list[Heading] = []
    seen: dict[str, int] = {}
    in_fence = False
    for line in markdown.splitlines():
        if _FENCE.match(line.strip()):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = _HEADING.match(line)
        if not match:
            continue
        level = len(match.group(1))
        if not (min_level <= level <= max_level):
            continue
        text = match.group(2)
        anchor = slugify(text)
        count = seen.get(anchor, 0)
        seen[anchor] = count + 1
        if count:
            anchor = f"{anchor}-{count}"
        headings.append(Heading(level, text, anchor))
    return headings


def build_toc(markdown: str, min_level: int = 2, max_level: int = 6) -> str:
    """Build a nested bullet list linking to each heading."""
    headings = find_headings(markdown, min_level, max_level)
    if not headings:
        return ""
    base = min(h.level for h in headings)
    lines = [f"{'  ' * (h.level - base)}- [{h.text}](#{h.anchor})" for h in headings]
    return "\n".join(lines)


def insert_toc(markdown: str, min_level: int = 2, max_level: int = 6) -> str:
    """Replace the text between the toc markers with a fresh table of contents.

    If the markers are missing, the document is returned unchanged.
    """
    start = markdown.find(START_MARKER)
    end = markdown.find(END_MARKER)
    if start == -1 or end == -1 or end < start:
        return markdown
    toc = build_toc(markdown, min_level, max_level)
    before = markdown[: start + len(START_MARKER)]
    after = markdown[end:]
    return f"{before}\n\n{toc}\n\n{after}"
