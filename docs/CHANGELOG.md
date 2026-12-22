# Changelog

Newest first. One entry for each session or change: what was done and why.

## 2026-12-22 · the shared pipeline (restructure step P12)

- The shared pipeline of `apcanario/toolkit` v0.26.1, by `template/adopt.py`: project template, guard, gate, board.
- New check `tests/check.py` (Python alone): the repo had none, so the gate would have run no test.
- Ruling: every `.md` file is documentation and runs no check. Why: no page is built from it. Cost if wrong: a broken path in a spec waits for the next code change.
- Ruling: no nightly run and no release (`[on_purpose]` in the profile). Cost if wrong: one line and `copier update`.
- Found, not fixed (`backlog/`): `setup.sh` does not copy `assets/`, so `logo.py` cannot read the logo. No engine, font, spec or asset file changed.
