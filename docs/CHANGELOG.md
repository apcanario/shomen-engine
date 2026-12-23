# Changelog

Newest first. One entry for each session or change: what was done and why.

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
