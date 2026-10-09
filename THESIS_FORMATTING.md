# UiS thesis layout: original versus custom

## Upstream originals
- `uis-original/thesis.tex` and `uis-original/README.md` are unmodified reference copies of https://github.com/uis-no/uis-thesis.
- Working files are at repository root. Do not blindly overwrite them; they may contain local work.

## Optional features that appear as comments in upstream
- `\\listoffigures`: generated figure list
- `\\listoftables`: generated table list
- `\\input{frontmatter/quote}`: optional quote page
- `\\input{frontmatter/abbrev}`: optional abbreviations (placeholder file created here)
- `\\input{frontmatter/symbols}`: optional symbols (placeholder file created here)
- `\\restricted`: **only** if thesis is authorized for restricted access
- `\\photo{...}`, `\\photocredit{...}`: optional cover photo and attribution (ensure permission)
- `\\bibliographystyle{apalike2}` and `\\bibliography{Bibliography}`: upstream examples, **not** ready-to-use Zotero integration
- `\\backmatter`: optional structural command

## Known differences in current working template
- Margins currently 32 mm versus 40 mm upstream. Not a verified UiS requirement.
- Main document uses a master working title and Data Science specialization placeholder. Verify actual Computational Engineering programme wording and department.
- Upstream style has a documented Windows XeLaTeX fix in the working copy.
- Zotero bibliography, figure/table lists and other options should be activated only after checking current local `thesis.tex` and changes.

## Safe change policy
Before updating `thesis.tex` from GitHub, commit/push local changes (or stash them) to avoid conflicts. Keep all edits reviewable. University-specific requirements must be independently verified before submission.
