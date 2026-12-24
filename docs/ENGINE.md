# How a request becomes a post

This repo makes the social posts and stories of Shomen Sports. This page explains the whole. [`design/DESIGN-SYSTEM.md`](../design/DESIGN-SYSTEM.md) holds the look; `specs/` holds the reasons.

**References.** `hud.py:N` is a file and its line N. File names are unique, so the folder is left out: `vid.py`, `cut.py` and `compose_still.py` are in `engine/v1-hud/`; `hud.py`, `logo.py`, `layouts*.py` and `run_*.py` are in `engine/v2-hud/`; `*-spec.md` and `hud-v2-deltas.md` are in `specs/`. The line numbers are those of the commit that last changed this page.

**Names.** The scripts and specs hold names of real athletes; some are minors. This page writes "athlete A". Do not copy a name from the code into a document, a file name or an example.

## The three systems
| System | Use | Code | Makes |
|---|---|---|---|
| HUD v1 | "Competes today" story | `engine/v1-hud/` | 1 layout: video 1080×1920, still 2160×3840 |
| HUD v2 | Call-up, medal bout, medal won, medal table | `engine/v2-hud/` | 10 layouts: stories, squares, 3:4 stills, videos |
| Swiss grid | Season recap, career statistics | **It has no code.** Only `specs/swiss-spec.md` | Nothing yet |

Choose by content, not by taste: `hud-spec.md:7`. Small pictures of each layout are in [`design/examples/`](../design/examples/).

## The flow
```mermaid
flowchart TD
  R["Request: photo + text + format"] --> Q{"Which content?"}
  Q -->|season recap| SW["Swiss grid: spec only, no code"]
  Q -->|competes today| V1["setup.sh v1"] --> CUT["Cut-out: GrabCut makes a mask. Look at the preview"]
  Q -->|call-up, result| V2["setup.sh v2 + logo SVG by hand"] --> K{"Photo use?"}
  K -->|cut-out| CUT --> CFG["Text: CONFIG (v1) or CFG + COMMON (v2)"]
  K -->|full photo, or no photo: tiles| CFG
  CFG --> L["Build: each element becomes one layer"] --> P0["Background, glows, athlete, grid"]
  P0 --> P1["Pass 1: graphics"] --> FX["Effects, only if they are on"] --> P2["Pass 2: text + logo"] --> G["Fine grain"]
  G --> S["still: PNG at 2x + QA picture"]
  G --> T["test: sheet of key frames"]
  G --> SEG["f0 f1: video segments"] --> ENC["ffmpeg joins and encodes the MP4"]
```

## The passes, and why in this order
1. **Background:** colour, glows, athlete, grid. The grid comes after the athlete so that it can be hidden where the athlete is.
2. **Pass 1, graphics:** slashes, card, bars, brackets, rulers.
3. **Effects:** glitch, scan lines, and in v1 also VHS and code rain. They change all pixels that are there at that moment.
4. **Pass 2, text and logo:** drawn after the effects. Thus an effect cannot reach them. The rule is in `hud-spec.md:330` and `hud-spec.md:372`.
5. **Fine grain** on everything. It is always on and is not an effect.

If you change the order, a glitch cuts through the name or the logo. A layer with shapes **and** text must become two layers, one for each pass. v2 does not do this everywhere: see "Where the specs and the code disagree" in the design system.

## Before you run: paths
The scripts have fixed paths. `setup.sh` puts files there and copies one engine flat into `/home/claude` (`setup.sh:10`).

| Path in the code | What | Who puts it there |
|---|---|---|
| `/home/claude/fonts/` | Tomorrow | `setup.sh` (`setup.sh:9`) |
| `/mnt/skills/examples/canvas-design/canvas-fonts/` | Geist Mono (`hud.py:13`, `vid.py:22`) | The claude.ai sandbox. The copy in `fonts/` is not read |
| `/home/claude/assets/shomen-logo.svg` | v2 logo (`logo.py:7`) | **Nobody.** Copy it by hand (backlog item 01) |
| `/mnt/user-data/uploads/1000123820.png` | v1 logo, white PNG (`vid.py:7`) | You. No PNG is in the repo; see below how to make it |
| `/mnt/user-data/outputs/` | Finished PNG | The folder must exist |

You need Python 3 with `pillow numpy opencv-python-headless matplotlib`, and `ffmpeg` for video. `setup.sh` does not look for `matplotlib` (`setup.sh:13`), but `logo.py` imports it (`logo.py:5`).

```bash
git clone --depth 1 https://github.com/apcanario/shomen-engine /home/claude/shomen
bash /home/claude/shomen/setup.sh v2                 # or v1
mkdir -p /home/claude/assets /mnt/user-data/outputs
cp /home/claude/shomen/assets/shomen-logo.svg /home/claude/assets/
cd /home/claude
```

**In another folder.** Do not change the repo. Work on a copy:
```bash
W=/path/to/scratch; mkdir -p $W/out                  # run from the clone of this repo
cp -r fonts assets engine/v2-hud/*.py $W/
sed -i "s#/mnt/skills/examples/canvas-design/canvas-fonts/#$W/fonts/#g; s#/mnt/user-data/outputs#$W/out#g; s#/home/claude#$W#g" $W/*.py
cd $W
```

Use one folder for each engine. For v1, copy `engine/v1-hud/*.py` in place of the v2 files. To make the v1 logo, run this in the v2 folder: `python3 -c "import logo; logo.logo_rgba(2880).save('logo.png')"`, then set `LOGO`. The `sed` does not change the runbooks: change the output path of the `ffmpeg` command yourself. The input paths under `/mnt/user-data/uploads/` stay: set them yourself.

## The cut-out (v1 and most v2 layouts)
There is one cut script for each photo. The boxes in it are pixels of that photo, so a new photo needs new boxes.

1. Make a small preview with a grid of 500 px and read the coordinates from it (`hud-spec.md:237`). Copy `cut.py`. Set the box of the athlete (`cut.py:4`), the empty boxes (`cut.py:5`) and the sure boxes for face and body (`cut.py:6`).
2. Run it. It writes a mask as large as the photo (`cut.py:16`) and a preview (`cut.py:18`). It prints x-min, x-max, y-min, y-max of the athlete.
3. Look at the preview. A bad edge does not stop the engine.
The mask is one grey channel: white = athlete. If your photo already has a mask, skip this step, but you still need the crop: the box around the athlete.

## HUD v1: the "today" story
One layout, "variant R". Red is the key colour, blue the second.

| Step | Where |
|---|---|
| Set photo, mask, crop (`y0,y1,x0,x1`), logo, text, coordinates | `vid.py:5-14` |
| Effects: `FX_VHS`, `FX_RAIN`, both `False` | `vid.py:17-18` |
| Prepare the athlete: scale, grade, halo | `vid.py:97-102` |
| Draw each layer at 2×, store at 1×. `fit()` makes long text smaller | `vid.py:133`, `vid.py:65`, `vid.py:35` |
| One frame: background to grid | `vid.py:275-287` |
| Pass 1, effects, pass 2. The rain is behind the athlete | `vid.py:292`, `vid.py:313`, `vid.py:314`; `vid.py:281` |
| Grain, then coordinates and moving ruler | `vid.py:333`, `vid.py:337` |
| Write a segment through ffmpeg | `vid.py:355-358` |

**The still** reads `vid.py` as text, cuts it at three comment marks and runs the parts at 2× (`compose_still.py:4-5`). It has its own list for each pass (`compose_still.py:41-42`) and its own switch, `FX_GLITCH` (`compose_still.py:2`).

```bash
python3 cut.py                    # then look at the preview
python3 vid.py test               # vid_test.png, 4 key frames; also prints the lowest hero text
python3 compose_still.py          # shomen-still.png 2160×3840 + qa.png. Fixed names: rename before the next athlete
timeout 285 python3 vid.py 0 200; timeout 285 python3 vid.py 200 400; timeout 285 python3 vid.py 400 600
```

The segments are `seg_0000.mp4`, `seg_0200.mp4`, `seg_0400.mp4`. Then join: `v1-hud/runbook.sh:12-14`. Result: H.264, 1080×1920, 30 frames each second, 20 s, no sound.

## HUD v2: call-ups and results
`hud.py` is the engine. A layout file says what is on the post.

| Layout | Function | Format | Photo | Runner |
|---|---|---|---|---|
| Story A, call-up, hero across | `layouts.py:243` | 1080×1920 | cut-out | `hud.py` |
| Story B, call-up, hero upright | `layouts.py:293` | 1080×1920 | cut-out | `hud.py` |
| Square A, stacked | `layouts.py:361` | 1080×1080 | cut-out | `hud.py` |
| Square B, split | `layouts.py:406` | 1080×1080 | cut-out | `hud.py` |
| Story C, medal bout | `layouts_bronze.py:77` | 1080×1920 | cut-out | `run_bronze.py` |
| Square C, medal bout | `layouts_bronze.py:190` | 1080×1080 | cut-out | `run_bronze.py` |
| Story W, medal won | `layouts_medal.py:216` | 1080×1920 | full photo | `run_medal.py` |
| Portrait W, medal won | `layouts_medal.py:290` | 1080×1440, still only | full photo | `run_medal.py` |
| Tiles, medal table | `layouts_portugal_tiles.py:53` | 1080×1440, still only | none | itself |
| Tiles story, table + statement | the same, `SHM_FMT=story` (`layouts_portugal_tiles.py:25`) | 1080×1920, still only | none | itself |

A still is twice these sizes. A video is these sizes.

### Inputs
- **Athlete:** one entry in `CFG` (`layouts.py:6`). Keys: `first` (with a space at the end), `last`, `hero` (the big word), `probe` (the hero word without accents, to measure its height), `cat`, `key` and `alt` (colours), `photo`, `mask`, `crop=(y0, y1, x0, x1)` in photo pixels. `caps` is not read.
- **Event:** the dictionary `COMMON` (`layouts.py:14`). Keys: `event`, `loc`, `date`, `where`, `cheer`, `hash`, `disc` (discipline), `l1` to `l3` (small labels at the top), `desc` (label beside the name), `sel` (national team), `status`, `conf` (text at 100%), `standby` and `foot` (bottom), `coord` (latitude, longitude). Look up `coord` for each event. The call-up layouts print `date // where`, not `loc`: put the year in `date`.
- **Text inside the layouts.** Not all text is in `CFG` and `COMMON`. Change these in your copy:
  - Event title of Story B and Square B: `layouts.py:305-311` and `layouts.py:416-420`, with the line below it. The word is also measured there: replace each copy.
  - The height `ALT 370 M` under the coordinates: `layouts.py:76`.
  - National team block of Story B and Square B: `layouts.py:215`.
  - ID labels under the barcode: `layouts.py:124`, `layouts.py:128`, `layouts.py:378`, `layouts.py:448`.
  - Medal layouts: `layouts_bronze.py:89`, `layouts_bronze.py:117`, `layouts_medal.py:106`, `layouts_medal.py:297`. The tiles: `layouts_portugal_tiles.py:27`, `layouts_portugal_tiles.py:63-64`, `layouts_portugal_tiles.py:74`, `layouts_portugal_tiles.py:127`, `layouts_portugal_tiles.py:148-149`, and the statement of the story, `layouts_portugal_tiles.py:153-157`.
  - Search each file for the old event name before you render.

### Steps in the code
| Step | Where |
|---|---|
| Set the output scale: 2 for a still, 1 for video | `hud.py:354`, `run_medal.py:6` |
| Choose the layout; make the canvas from the format | `layouts.py:451-454`, `hud.py:163` |
| Register a layer: `mk(name, draw, anim, text=False)`, or a word letter by letter (always pass 2) | `hud.py:172`, `hud.py:177` |
| Prepare the cut-out, or the full photo with a dark gradient | `hud.py:191`, `layouts_medal.py:41` |
| Prepare glows, grid, grain | `hud.py:252` |
| One frame: background, glows, athlete, grid | `hud.py:267-276` |
| Pass 1, then effects if the layout set `post.fx` | `hud.py:283`, `hud.py:290` |
| Gauge, crosshair, coordinates, status cells | `hud.py:292`, drawn by `layouts.py:48` |
| Pass 2, then flash and shake (video), then grain | `hud.py:297-305` |
| Save a still, a test sheet or a segment | `hud.py:324` |

### Run it
```bash
python3 hud.py <cfg> story still        # or square. PNG at 2x + /home/claude/qa_<name>.png
python3 hud.py <cfg> story test         # test_<name>.png, 6 key frames
timeout 280 python3 hud.py <cfg> story 0 300; timeout 280 python3 hud.py <cfg> story 300 600
python3 run_bronze.py <cfg> <story|square> <still|test|f0 f1>
python3 run_medal.py <story|portrait> <still|test|f0 f1>     # portrait: still only
python3 layouts_portugal_tiles.py       # SHM_FMT=story for the story
```

`<cfg>` is the key of the `CFG` entry. It goes into the file name, so think before you use a person's name. `<name>` is `shomen-<cfg>-convocatoria-<format>` (`hud.py:359`). A segment has the frames `f0` to `f1 - 1` and the name `seg_<name>_<f0 with 4 digits>.mp4`. The first second is almost black: nothing has come in yet. Join the segments; for a square use `-b:v 8M -maxrate 11M -bufsize 16M`:
```bash
printf "file seg_<name>_0000.mp4\nfile seg_<name>_0300.mp4\n" > list.txt
ffmpeg -y -f concat -i list.txt -c:v libx264 -preset fast -b:v 9M -maxrate 13M -bufsize 18M -pix_fmt yuv420p -profile:v high -r 30 -movflags +faststart <name>.mp4
```

**Effects.** `hud.py` alone has none. The switch is the variable `SHM_FX`: the bout layouts are **on** without it (`layouts_bronze.py:26`), Story W is off (`layouts_medal.py:32`). The tiles always have them (`layouts_portugal_tiles.py:175`). Portrait W has none. For a clean bout post: `SHM_FX=0 python3 run_bronze.py ...`.
**Check each result.** Look at the QA picture: yellow bands show the zones where no important text may be. For the tiles the bands are wrong (they are those of a square), so use `qa_tiles<N>.png`, which has none. Read the output: v2 stories print a baseline and `(<=1600)`; Portrait W `(<=1380)`; squares a baseline without a limit (keep it below 1050); the tiles `overlap check`. For a video use `ffprobe` and look at 3 frames.

## How to add an athlete
- **v1:** change the CONFIG block and make a new mask. Then set the scale, which is outside CONFIG and in two files: the `0.90` in `vid.py:97` and in `compose_still.py:24`. New value = about 1130 ÷ height of the crop in photo pixels. The place is in `vid.py:103` (centre, top).
  - **A short name becomes too large** and pushes the text below y 1600. Read `hero text ends at y=`. If it is more than 1600, make `sz=120` smaller, for example 100 (`vid.py:164`).
- **v2 call-up:** make the mask. Add a `CFG` entry in your copy of `layouts.py`. Change `COMMON`.
  - **Then change `build()`** (`layouts.py:451-454`). It gives layouts A to one fixed key. Each other key gets layouts B. To get Story A and Square A, change the key in **both** lines there.
  - Each layout has a fixed scale and position for its first photo: `post.athlete(photo, mask, crop, scale, cx, top, fade)`. All but `crop` are post pixels; `scale` is post pixels for each photo pixel, `cx` the centre, `top` the top of the drawn crop, `fade` where the photo ends (`layouts.py:250`, `layouts.py:301`, `layouts.py:374`, `layouts.py:414`). For another photo, start with scale = drawn height ÷ height of the crop in photo pixels. The first photos were drawn about 1450 high in Story A, 1310 in Story B, 960 in Square A and 1380 in Square B.
- **v2 medal bout or medal won:** each file has its own `CFG` (`layouts_bronze.py:20`, `layouts_medal.py:28`) and its own `COMMON.update`. `run_medal.py` has a fixed key (`run_medal.py:8`). The output name is fixed and holds an old name: change it (`run_bronze.py:9`, `run_medal.py:10`).
- **v2 tiles:** edit `MEDALS` (`layouts_portugal_tiles.py:15`). The two lines after the list add one more real row, unless an environment variable is `0`: delete both in your copy (`layouts_portugal_tiles.py:23-24`). The file name is fixed too (`layouts_portugal_tiles.py:190`). The grid has 3 rows: 3 silver at the left, 3 bronze at the right. There is no gold column. With fewer than 6 medals a total tile fills the last place at the right, so use at most 2 bronze then.

## How to add a layout
1. Write `def story_X(post):` in a layout file. Set `post.glows`, call `post.athlete(...)`, then `post.mk(...)` for each element.
2. Graphics: leave `text` out. Text and logo: `text=True`. One layer never holds both.
3. Use the shared parts: `top_slashes`, `label_stack`, `logo`, `status_block`, `card_row_bar`, `cheer_row`, `underline`, `bottom_decor_story` (`layouts.py:105-234`). Send a key to it in `build()`.
4. Read the scale as `hud.OS`. `OS` alone is an old copy, because the files use `from hud import *`.
5. Change at least three of the six points in `hud-spec.md:202`. Then write the layout in a spec and raise its version line.

## How to add a format
1. `Post` knows two: `story`, and everything else is a square (`hud.py:163`). Make a class that sets its own size, as `layouts_medal.py:39` does.
2. The QA picture has bands for story and square only (`hud.py:331`). Draw your own, as `run_medal.py:17` does.
3. Coordinates are fixed pixels. A layout does not move to another format by itself: write a new one.

## What breaks most easily
1. **The v2 logo.** Without the SVG, the import of `logo.py` stops with `FileNotFoundError`.
2. **A new key gets layout B**, with no message.
3. **Old text stays** in the layouts, or in a file name.
4. **The marks in `vid.py`.** The still cuts the file at them. `tests/check.py` looks for them.
5. **`COMMON` is shared.** An import of `layouts_bronze`, `layouts_medal` or the tiles changes it for all (`layouts_bronze.py:14`). Render one family in each process. Set your values after the import.
6. **Long text.** `fit()` handles hero, category and cheer. Event lines in the 3:4 card and dates have less care. Nothing stops when text overlaps: only the tiles print `overlap check`, and they also go on.
7. **Close pairs.** In v2 stories the bottom slashes cover part of the barcode and its ID label. In Square A the footer is directly below the cheer. In Story C the cheer and the hashtag touch; in Portrait W the hashtag and the team line almost touch. This comes from the fixed coordinates.
8. **Fonts.** v1 uses Work Sans with a message (`vid.py:30`). v2 stops. **Time:** The sandbox stops a command after 300 s. Render in segments.

`python3 tests/check.py` checks that files parse and paths exist. It renders nothing.
