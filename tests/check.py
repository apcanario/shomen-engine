#!/usr/bin/env python3
"""The check of this repo. Python 3.11+ alone: no package, no render, nothing written.

python3 tests/check.py [root]    exit 1 and one line for each fault
"""
import ast
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tomllib
import xml.dom.minidom

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).parent.parent).resolve()
TTF = (b"\x00\x01\x00\x00", b"OTTO", b"true")
bad = []


def files(pattern):
    return [p for p in sorted(ROOT.rglob(pattern)) if p.is_file() and ".git" not in p.relative_to(ROOT).parts]


def parse(pattern, how):
    for path in files(pattern):
        try:
            how(path.read_text(encoding="utf-8"), str(path))
        except Exception as e:                       # each parser has its own error type
            bad.append(f"{path.relative_to(ROOT)}: does not parse: {e}")


parse("*.py", lambda text, name: compile(text, name, "exec"))
parse("*.json", lambda text, name: json.loads(text))
parse("*.toml", lambda text, name: tomllib.loads(text))
parse("*.svg", lambda text, name: xml.dom.minidom.parseString(text))

bash = shutil.which("bash")
for path in files("*.sh"):
    got = subprocess.run([bash or "sh", "-n", path.as_posix()], capture_output=True, text=True)
    if got.returncode:
        bad.append(f"{path.relative_to(ROOT)}: does not parse: {got.stderr.strip()}")

for path in files("*.ttf"):
    if path.read_bytes()[:4] not in TTF:
        bad.append(f"{path.relative_to(ROOT)}: not a font file")

# setup.sh copies one engine folder flat: a module of the repo must be in the folder that imports it.
local = {p.stem for p in (ROOT / "engine").rglob("*.py")}
for path in sorted((ROOT / "engine").rglob("*.py")):
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except SyntaxError:
        continue                                     # named above
    for node in ast.walk(tree):
        names = [a.name for a in node.names] if isinstance(node, ast.Import) else \
            [node.module] if isinstance(node, ast.ImportFrom) and node.module else []
        for name in names:
            if name in local and not (path.parent / f"{name}.py").is_file():
                bad.append(f"{path.relative_to(ROOT)}: imports {name}, which is not in its folder")

# A runbook names scripts of its own engine.
for path in sorted((ROOT / "engine").rglob("runbook.sh")):
    for name in re.findall(r"python3 (\w+\.py)", path.read_text(encoding="utf-8")):
        if not (path.parent / name).is_file():
            bad.append(f"{path.relative_to(ROOT)}: names {name}, which is not in its folder")

# compose_still.py reads vid.py as text and cuts it at these marks.
still, vid = ROOT / "engine/v1-hud/compose_still.py", ROOT / "engine/v1-hud/vid.py"
if still.is_file() and vid.is_file():
    text = vid.read_text(encoding="utf-8")
    for mark in re.findall(r"\.split\('([^']+)'\)", still.read_text(encoding="utf-8")):
        if mark not in text:
            bad.append(f"engine/v1-hud/vid.py: the mark {mark!r} that compose_still.py cuts at is gone")

# Links and paths that the own docs name.
for path in [ROOT / "README.md", ROOT / "AGENTS.md", *sorted((ROOT / "specs").glob("*.md"))]:
    if not path.is_file():
        bad.append(f"{path.relative_to(ROOT)}: missing")
        continue
    text = path.read_text(encoding="utf-8")
    links = [(path.parent, t) for t in re.findall(r"\]\((?!\w+:|#)([^)#\s]+)[^)]*\)", text)]
    links += [(ROOT, t) for t in re.findall(r"`((?:specs|engine|fonts|assets|tests)/[\w./-]+)`", text)]
    for base, target in links:
        if not (base / target).exists():
            bad.append(f"{path.relative_to(ROOT)}: {target} does not exist")

print("\n".join(bad) if bad else "check: OK")
sys.exit(1 if bad else 0)
