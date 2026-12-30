## How work runs here (router, from the vault system/pipeline/router.md)
1. Read `.agent/profile.toml`, then `docs/NEXT.md`. Pedro's `Notes:` line and carried items come first.
2. Before you start, say in one line where the task should run (`system/pipeline/places.md` in the vault). If it can run cheaper with the same quality, say so and give the line to paste there.
3. Class the request: type `code`, `text` or `data` (default: the profile's `type`); size `trivial`, `row`, `bundle` or `product`.
4. Say in one line which stages will run. The list is in the vault's `system/pipeline/manifest.toml`: the type's stages, less the ones its size drops.
5. Open a stage file (`system/pipeline/stages/<stage>.md` in the vault) only when that stage starts. Do not read them all.
6. Ask one question only when the type is unclear. Otherwise decide and write one `Ruling:` line.
7. No "done" without fresh output of the profile's commands. Agents never run `commands.full`.
8. End each session: write `docs/NEXT.md` in the hand-off shape of `stages/record.md`. Every hand-off names the next step, its place and its model.
9. All text for Pedro follows the Minto Pyramid Principle: the main point first, then at most three points that do not overlap, then the proof under each.

The process is defined in `apcanario/personal-assistant-vault`, `system/pipeline/`. This repo holds only what is special to it.

# shomen-engine

This repo had no `CLAUDE.md`. Its rules stay where they were written. Read the one the task needs.

- `README.md`, "Use from the Karate project": `setup.sh` stages the fonts and one engine; then the engine's `runbook.sh`.
- `README.md`, "Rules the code enforces": font weights, two-pass compositing, FX flags, fonts.
- `README.md`, "Updating": what to commit when a build changes the engine.
- `specs/hud-spec.md`: HUD system v1. §2.1 Instagram safe zones, §8.4 FX pass (opt-in only), §9 "Hard rules".
- `specs/hud-v2-deltas.md`: what HUD v2 changes, and its runbook.
- `specs/swiss-spec.md`: the Swiss-grid system. §9 "Hard rules".

## Commands
- `python3 tests/check.py` is the check: code and data files parse, imports and runbook scripts are in their engine folder, named paths exist. Python 3.11+ alone, nothing to install. It renders nothing: each `runbook.sh` has its own verify step.
- `npm` is not used. `python3 .agent/gate.py run --base origin/main` runs the check only when a changed file can break it (`.agent/gate.toml`). `sh scripts/guard/verify.sh` is what the check `gate` runs on a pull request: changelog, guard files, board, secrets, gate.
- To run the engines (not needed for the check): `pip install pillow numpy opencv-python-headless matplotlib`, and `ffmpeg`.
- `backlog/` is the queue, one file per item; `docs/BACKLOG.md` is made from it, never edited. `python3 .agent/board.py next --agent`, `add "<title>" --size S --done-when "<line>"`, `claim <id>`, `done <id>`, then `view`.

## Rules
- Work on a branch and open a pull request: the checks `gate` and `guard` run there.
- Each change gets a `docs/CHANGELOG.md` entry in the same commit.
- The Karate claude.ai Project clones this repo and runs `setup.sh`: keep `setup.sh`, `engine/`, `fonts/`, `specs/` and `assets/` at their paths.
