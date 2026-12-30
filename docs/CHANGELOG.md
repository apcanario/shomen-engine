# Changelog

Newest first. One entry for each session or change: what was done and why.

## 2026-12-30 · the Minto Pyramid Principle (row MP-1)

MP-1 · 2026-12-30 · 13:42 to 13:42 UTC · 1 min

`AGENTS.md` has one rule more: all text for Pedro follows the Minto Pyramid Principle.

## 2026-12-24 · the engine and the design system are documented (restructure row CL-shomen)

- New `docs/ENGINE.md`, `design/DESIGN-SYSTEM.md`, `design/tokens.json` (Design Tokens 2025.10) and `design/examples/` (12 small pictures, a plain figure in place of a photo). Dated facts in `portfolio/notes.md`. Links in the README.
- Why: three specs and two engines had no page that explains the whole.
- Found, not repaired: 22 places where a spec or the README and the code disagree. The list is in `design/DESIGN-SYSTEM.md`.
- Ruling: the token file holds only values that the code uses, so the Swiss grid is not in it. Cost if wrong: add one group.
- Ruling: the documents give file and line, not links with a commit. Cost if wrong: the numbers go out of date when the code changes.
- No engine, spec, font, asset or `setup.sh` changed.

## 2026-12-23 · the shared pipeline kept in line: toolkit v0.27.0, v0.28.0 and v0.28.1

- Guard of `apcanario/toolkit` v0.27.0, v0.28.0 and v0.28.1, by `guard/update-all.sh`: only the files that the toolkit owns. v0.28.0 lets the check `gate` run on several machines; v0.28.1 gives each download a time limit and a second server.
- The newest project template, by `copier update`.
- No file of the product changed. Written after the merges, from the git history.

## 2026-12-22 · the shared pipeline (restructure step P12)

- The shared pipeline of `apcanario/toolkit` v0.26.1, by `template/adopt.py`: project template, guard, gate, board.
- New check `tests/check.py` (Python alone): the repo had none, so the gate would have run no test.
- Ruling: every `.md` file is documentation and runs no check. Why: no page is built from it. Cost if wrong: a broken path in a spec waits for the next code change.
- Ruling: no nightly run and no release (`[on_purpose]` in the profile). Cost if wrong: one line and `copier update`.
- Found, not fixed (`backlog/`): `setup.sh` does not copy `assets/`, so `logo.py` cannot read the logo. No engine, font, spec or asset file changed.
