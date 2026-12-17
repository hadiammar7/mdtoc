from mdtoc import build_toc, insert_toc, slugify


def test_slugify_basic():
    assert slugify("Getting Started") == "getting-started"


def test_slugify_strips_punctuation_and_code():
    assert slugify("Use `mdtoc` now!") == "use-mdtoc-now"


def test_build_toc_nests_levels():
    doc = "# Title\n## One\n### One A\n## Two\n"
    assert build_toc(doc) == "- [One](#one)\n  - [One A](#one-a)\n- [Two](#two)"


def test_build_toc_skips_code_fences():
    doc = "## Real\n```\n## Not a heading\n```\n"
    assert build_toc(doc) == "- [Real](#real)"


def test_duplicate_headings_get_unique_anchors():
    doc = "## Notes\n## Notes\n"
    assert build_toc(doc) == "- [Notes](#notes)\n- [Notes](#notes-1)"


def test_insert_toc_between_markers():
    doc = "# T\n<!-- toc -->\nold\n<!-- tocstop -->\n## A\n"
    out = insert_toc(doc)
    assert "- [A](#a)" in out
    assert "old" not in out


def test_insert_toc_without_markers_is_unchanged():
    doc = "# T\n## A\n"
    assert insert_toc(doc) == doc
