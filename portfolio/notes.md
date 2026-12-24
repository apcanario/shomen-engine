# Notes for the case study

One dated line per thing worth telling, with a pointer to a commit or a file.

- 2026-09-17: first posts of the HUD look: two stills and one 20 s video, in Work Sans. Proof: `hud-spec.md:129`, `hud-spec.md:377`.
- 2026-09-18: Thin and ExtraLight are banned after a name was not readable on a phone. Proof: `hud-spec.md:95`; the code refuses them: `vid.py:26`.
- 2026-09-18: glitch on text is removed; effects become an option that is off, and text is drawn after them. Proof: `hud-spec.md:309`, `hud-spec.md:330`.
- 2026-09-24: HUD v2 makes four files for each athlete: story and square, each as still and video. Proof: `hud-v2-deltas.md:3`.
- 2026-09-28: the engine, specs and fonts move to this repo, so that a chat project does not carry about 130 KB of code with each message. Proof: commit `bdb1630`, `README.md:3`.
- 2026-10-15: the logo is drawn from the SVG. Proof: commit `e61f8e8`, `logo.py:26`.
- 2026-10-17: a layout with the full photo as background, with no cut-out. Proof: commit `e789fcf`, `layouts_medal.py:41`.
- 2026-10-17: small text over a photo goes from grey to white, because grey was not readable. Proof: commit `aa55926`, `layouts_medal.py:20`.
- 2026-10-17: a table layout measures its own text and its contrast. Proof: commit `00ede6e`, `layouts_portugal_tiles.py:179-183`.
- 2026-12-22: first automatic check of the repo. Proof: commit `f085f46`, `tests/check.py`.
- 2026-12-24: all 11 layouts rendered in a clean container with a plain figure in place of a photo. Proof: `design/examples/`.
- 2026-12-24: 22 places where a spec or the README and the code disagree are listed. Proof: `design/DESIGN-SYSTEM.md`, "Where the specs and the code disagree".
