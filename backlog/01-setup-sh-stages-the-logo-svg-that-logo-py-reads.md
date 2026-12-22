---
id: 01-setup-sh-stages-the-logo-svg-that-logo-py-reads
type: code
size: S
state: ready
blocked_by: []
touches:
needs_pedro:
place:
model:
done_when: after `bash setup.sh v2`, /home/claude/assets/shomen-logo.svg exists and tests/check.py fails without it
claim:
---

# setup.sh stages the logo SVG that logo.py reads

`engine/v2-hud/logo.py` reads `/home/claude/assets/shomen-logo.svg`. `setup.sh` copies fonts and `engine/v*-hud/*.py` only, so a fresh v2 set-up fails when `hud.py` imports `logo`. Found 22 Dec 2026 by reading both files.
