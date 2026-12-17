"""mdtoc: generate a table of contents for Markdown files."""

from .core import build_toc, insert_toc, slugify

__all__ = ["build_toc", "insert_toc", "slugify"]
__version__ = "0.1.0"
