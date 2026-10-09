# Computational Engineering master's thesis – UiS

Private, topic-independent thesis workspace using an adapted [UiS LaTeX template](https://github.com/uis-no/uis-thesis).

## Start
1. Install MiKTeX with XeLaTeX and VS Code LaTeX Workshop.
2. Clone the repo and open `thesis.tex`.
3. Build using XeLaTeX. Edit `chapters/*.tex` and regenerate PDF.
4. Run `pip install -e ".[dev]"` then `python -m pytest` for the example Python test.

## Folders
`chapters/`, `frontmatter/`, `appendices/` contain report text; `src/`, `tests/`, `notebooks/` contain research code; `figures/`, `results/`, `data/` contain research artifacts; `research/` and `references/` contain notes and literature.

## Before final submission
- The department and specialization codes are placeholders (currently **Data Science**, not Computational Engineering).
- Cite sources from the `.bib` database only after setting up a reference package and style.
- Obtain approved UiS logo assets; a plain-text fallback appears until then.
- Confirm UiS rules for formatting, AI declarations, and official submission.
- Never push confidential industry data without authorization.

**Build status:** Not yet compiled or visually verified.

See [UPSTREAM.md](UPSTREAM.md) for attribution and license.
