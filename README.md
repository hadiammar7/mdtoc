# mdtoc

A small command-line tool that builds a table of contents for a Markdown file,
with links that match GitHub's heading anchors.

<!-- toc -->

- [Features](#features)
- [Install](#install)
- [Usage](#usage)
  - [Print a table of contents](#print-a-table-of-contents)
  - [Update a file in place](#update-a-file-in-place)
- [Use it from Python](#use-it-from-python)
- [Run the tests](#run-the-tests)
- [License](#license)

<!-- tocstop -->

## Features

- Nested bullet list that follows your heading levels
- GitHub-style anchors, including unique anchors for repeated headings
- Ignores `#` lines inside fenced code blocks
- Can rewrite the table of contents inside a file between two markers
- No dependencies beyond the Python standard library

## Install

```bash
pip install .
```

## Usage

### Print a table of contents

```bash
mdtoc README.md
```

Choose which heading levels to include:

```bash
mdtoc README.md --min 2 --max 3
```

### Update a file in place

Put these two markers where you want the table of contents:

```markdown
<!-- toc -->
<!-- tocstop -->
```

Then run:

```bash
mdtoc README.md --in-place
```

Everything between the markers is replaced each time, so it stays up to date.

## Use it from Python

```python
from mdtoc import build_toc

print(build_toc(open("README.md").read()))
```

## Run the tests

```bash
pip install pytest
pytest
```

## License

MIT
