# Design system of the Shomen posts

What the posts look like, and where each value lives. How to run the engines: [`docs/ENGINE.md`](../docs/ENGINE.md), which also says in which folder each file is. Values as data: [`tokens.json`](tokens.json). **The engines do not read that file.** They hold their own numbers; if you change a number in the code, change it there too.

**Rule** = a spec says it, or all layouts do it. **Choice** = one post or one layout has it; you may choose again.
All sizes are 1× pixels: a story is 1080×1920. A still is drawn at 2×.

This page describes the HUD systems v1 and v2. The Swiss grid has a spec and no code: see the last part.

## Principles
- White carries the message. Red and blue are highlights, together at most about 10% of the surface. Rule: `hud-spec.md:360`.
- One key colour and one second colour (`alt`) for each post. Rule: `hud-spec.md:361`.
- Only the elements on this page. No icons, drawings, brush, text gradient or drop shadow. Rule: `hud-spec.md:367`.
- Text exactly as supplied, in Portuguese (PT-PT). Rule: `hud-spec.md:366`, `hud-spec.md:34`. In text the brand is `SHOMEN`, without the line over the O: `hud-spec.md:368`.

## Colours
| Name | Value | Use | Where | Kind |
|---|---|---|---|---|
| BG | `#090A0E` | Canvas; dark text on a colour | `vid.py:43`, `hud.py:12` | Rule |
| PANEL | `#0E1016`, 85% | Card | `vid.py:176`, `layouts.py:169` | Rule |
| WHITE | `#F5F6F8` | Main text | `hud.py:12` | Rule |
| GREY | `#969CA8` | Second text, small labels | `hud.py:12` | Rule |
| DIM | `#464C5A` | Third text, in the free zones only | `hud.py:12` | Rule |
| RED | `#FF2A50` | Key: today, live, result | `hud.py:11` | Rule |
| BLUE | `#54C8FF` | v1 only: countdown, data | `vid.py:43` | Rule, v1 |
| GREEN | `#22E080` | v2: Portugal, key or alt | `hud.py:11` | Rule, v2 |
| YELLOW | `#FFD23F` | v2: very small accents; "gold" text in medal posts | `hud.py:11`, `layouts_medal.py:19` | Rule, v2 |
| BRONZE | `#C8864A` | The word BRONZE, bronze tile | `layouts_medal.py:18` | Choice, medal posts |
| BRONZE text | `#DEA060` | Bronze text on a tile | `layouts_portugal_tiles.py:13` | Choice, tiles |
| SILVER / text | `#C6CCD6` / `#D6DBE4` | Silver tile / its text | `layouts_portugal_tiles.py:12` | Choice, tiles |
| LITE | `#E2E5EC` | Small text over a photo, in place of grey | `layouts_medal.py:20` | Rule for full photo: `layouts_medal.py:6` |

**Which key colour?** v1: red for "today" and results, blue for "tomorrow" and news (`hud-spec.md:83-84`). v2: one key for each athlete, red or green, and the other one is `alt` (`hud-v2-deltas.md:31`). The category box always has the colour `alt` in v2 and blue in v1.

**White lines** are white with alpha: border 15% (`layouts.py:169`), grid 4.5% (`hud.py:263`), rulers 35% (`hud.py:71`). Rule: `hud-spec.md:74`, `hud-spec.md:80`.

**Glows.** Two soft circles: key colour where the big slashes are (radius 0.95 × width, strength 0.30), `alt` in the opposite corner (1.0 × width, 0.20 to 0.22). Rule: `hud-spec.md:87`; code `vid.py:91`, `layouts.py:245`. The third, bronze glow is a choice: `layouts_medal.py:220`.
**Grain.** Fine noise, always on: `vid.py:219`, `hud.py:265`. Rule: `hud-spec.md:91`.

## Type
Two families. **Tomorrow** for all words. **Geist Mono** for numbers that move, because its digits have one width. Light 300 to Black 900 only; Thin and ExtraLight stop the engine (`vid.py:26`, `hud.py:32`). Rule: `hud-spec.md:369`. The idea is contrast: Light beside Black.

| Role | Weight | Spec, story / square | v1 | v2 story | v2 square |
|---|---|---|---|---|---|
| Hero word | Black | 150 / 120–140 | 150 `vid.py:152` | 150 at most `layouts.py:264` | 150 at most `layouts.py:368` |
| First name | Light | 96–120 / 80–96 | 120 at most `vid.py:164` | 106 (A), 64 (B), 60 to 72 (C, W) `layouts.py:278` | 96 (A), 52 (B), 92 (C) `layouts.py:379` |
| Surname | Black, key colour | as first name | same | same; white in Square B | same |
| Cheer | Black | 88 / 84 | 88 `vid.py:201` | 88 `layouts.py:201` | 58, 62 `layouts.py:402` |
| Hashtag | SemiBold, key colour | 40 / 40 | 40 `vid.py:200` | 40 | 34, 32 |
| Event | Bold | 46–52 / 40 | 46 `vid.py:183` | 44 `layouts.py:183` | 38 `layouts.py:392` |
| Place | Light | 34 / 26 | 34 `vid.py:182` | 28 `layouts.py:186` | 26 `layouts.py:394` |
| Category | Bold | 40–50 / 38 | 46 `vid.py:197` | 46 (bar), 40 (chip) `layouts.py:196` | 38 `layouts.py:396-400` |
| Small label near hero text | Medium | 18 / 16–17 | 18 `vid.py:157` | 18 | 13–18 |
| Small label in free zone | Medium | 14–15 / 15 | 13–14 | 14 `layouts.py:147` | 11–13 |

The table of the spec is `hud-spec.md:97-112`. Sizes are rules; "at most" means that the code makes the text smaller until its **width** fits. It does not look at the height: a short name in v1 stays at 120 and must be made smaller by hand.
- **Spacing between letters** is drawn letter by letter (`hud.py:60`). Small labels +2.5 to +4, place +2, hero 0. Rule: `hud-spec.md:119`.
- **Vertical place** is measured from the ink, with a word without accents (`hud-spec.md:120`). In the code this word is `HEN` or `probe`.
- `Ł` is not in the font; v2 draws it as L with a line: `hud.py:65`.

## Grid, margins and safe zones
| Item | Value | Where | Kind |
|---|---|---|---|
| Line grid | 54 px squares, hidden behind the athlete | `vid.py:125-129`, `hud.py:260-263` | Rule `hud-spec.md:139` |
| Side margin, story and 3:4 | 64 (text from x 64 to 1016) | `hud-spec.md:172` | Rule |
| Side margin, square | 56 (56 to 1024) | `hud-spec.md:62` | Rule |
| Logo inset, story | 84 | `vid.py:145`, `layouts.py:248` | Rule |
| Slash angle | 60° | `hud.py:17` | Rule |
| Tile grid | 2 columns, gaps 16 and 14, row 222 (3:4) or 198 (story) | `layouts_portugal_tiles.py:78` | Choice |

**Story safe zones** (`hud-spec.md:50`). Rule: hero text rests between y 260 and y 1600. Above 250 and below 1600 Instagram draws its own buttons: only decoration there. The code does not stop you: it prints the lowest text (`vid.py:215`) and paints yellow bands on the QA picture (`hud.py:331`).
**Square safe zone** (`hud-spec.md:60`): logo, name and hero between y 135 and y 945, because the profile grid cuts the picture.
**3:4:** the QA picture has bands of 60 at the top and the bottom (`run_medal.py:17`). Choice.

## Elements
| Element | Look | v1 | v2 | Kind |
|---|---|---|---|---|
| Big slashes | Set of four at 60°: 64 and 44 wide in key, 5 in alt, thin line. In a corner | `vid.py:137-140` | `layouts.py:140` | Rule; the corner is a choice |
| Bottom slashes | Three, in the free bottom corner | – | `layouts.py:131` | Choice, v2 |
| Mini slashes | 16 wide, 30 high, at the footer | `vid.py:208` | `layouts.py:110` | Rule |
| Logo brackets | 32 long, 3 thick, red and blue | `vid.py:151` | none, on purpose `hud-v2-deltas.md:32` | Rule, v1 |
| Corner brackets | 22–26 long, 2 thick, white | `vid.py:180` | `layouts.py:253` | Rule |
| Ruler | Ticks of 6, each fifth 12, step 8 | `vid.py:56` | `hud.py:71` | Rule |
| Crosshair + coordinates | Circle of 24, four arms, small centre dot, latitude and longitude. Never on the athlete | `vid.py:158` | `layouts.py:67` | Rule |
| Arc gauge | Rings of 46, 58 and 66 around the crosshair | – | `layouts.py:59-64` | Rule, v2 |
| Status cells | 12 (story) or 8 (square) slanted cells, then `100% // CONFIRMADO` | – | `layouts.py:85`, `layouts.py:159` | Rule, v2 |
| Three-colour bar | 40% green, 55.5% red, 4.5% yellow | – | `layouts.py:28` | Rule, v2 |
| Barcode, dot matrix | Decoration at the bottom | – | `layouts.py:38`, `layouts.py:42` | Rule, v2 |
| Card | Two cut corners, border, 6 px bar at the left: key over alt | `vid.py:174` | `layouts.py:165` | Rule; the cut is 28 in v1, 22 to 28 in v2 |
| Category bar | Box with 10% fill and a solid tab `CATEGORIA` | `vid.py:189-192` | `layouts.py:189` | Rule |
| Category chip | Small box with cut corners, in place of the bar | – | `layouts.py:348` | Rule |
| Line under the name | 4 thick, white, with a small label beside it | `vid.py:171` | `layouts.py:234` | Rule |
| Upright word | Hero or title turned 90°, reads upward, thin line beside it | – | `layouts.py:318` | Rule |
| Dark band | Behind a hero word that lies on the photo | – | `layouts.py:257` | Choice, Story A |
| National team block | `SELEÇÃO NACIONAL` Light, `PORTUGAL` Black | – | `layouts.py:215` | Choice |
| Tile | One cut corner of 18, medal colour: fill 5%, border 80%, 2 thick | – | `layouts_portugal_tiles.py:45`, `layouts_portugal_tiles.py:29-30` | Choice, tiles |
| Live dot | Red, radius 6, blinks. "Today" posts only | `vid.py:156` | – | Rule, v1 |
| Footer | Thin line at y 1846, `SHOMEN © 2026` | `vid.py:206` | `layouts.py:105` | Rule |

The spec for these is `hud-spec.md:133-151`.

## Layouts
Pictures: a plain figure in place of the photo, invented text. In some, the event title in the code was also replaced.

| Layout | What makes it different | Picture |
|---|---|---|
| v1 Story R | Hero top right, one-line name, card with bar, hashtag left, cheer right | [clean](examples/v1-story-r.jpg), [glitch](examples/v1-story-r-glitch.jpg) |
| v2 Story A | Hero across the photo on a dark band | [picture](examples/v2-story-a.jpg) |
| v2 Story B | Slashes and status left, logo right, hero upright at the right, event as title | [picture](examples/v2-story-b.jpg) |
| v2 Story C | Medal bout: three-line hero at the left, title upright at the right | [picture](examples/v2-story-c.jpg) |
| v2 Story W | Full photo, no card, logo in the top corner | [picture](examples/v2-story-w.jpg) |
| v2 Portrait W | Full photo, 3:4, text at the right, title upright at the left | [picture](examples/v2-portrait-w.jpg) |
| v2 Square A | Logo left, hero right, athlete in the centre | [picture](examples/v2-square-a.jpg) |
| v2 Square B | Athlete left, all text in a right column | [picture](examples/v2-square-b.jpg) |
| v2 Square C | Hero stack left, athlete right, slashes at the bottom right | [picture](examples/v2-square-c.jpg) |
| v2 Tiles | No photo: one tile for each athlete | [3:4](examples/v2-tiles-portrait.jpg), [story](examples/v2-tiles-story.jpg) |

Two posts that go out together differ in at least three of six points: slash corner, hero place, name lines, category box, cheer side, athlete place. Rule: `hud-spec.md:202-209`.
The spec also describes a blue "tomorrow" story (`hud-spec.md:185`), an action-photo story (`hud-spec.md:196`), two more squares (`hud-spec.md:227-228`) and a duo square (`hud-spec.md:386`). **No code here makes them as described.**

## Photos
- **Cut-out** (rule): the athlete stands on the canvas, in full colour, a little cooler and with more contrast. Contrast ×1.10, red ×0.97, blue ×1.04 in v1 (`vid.py:101`); ×1.09, ×0.975, ×1.03 in v2 (`hud.py:199`). Never one colour or two. Spec: `hud-spec.md:243`.
- **Halo** in the key colour, 10%: `vid.py:102`, `hud.py:209`. Rule: `hud-spec.md:245`.
- **Fade** to the canvas at the bottom, before the name: v1 y 990–1175 (`vid.py:103`). Rule: no white text on a white uniform, `hud-spec.md:365`.
- **Full photo** (choice, medal won): the photo fills the frame and goes dark under the text (`layouts_medal.py:41`). Face high, at least 300 px of clean photo between chin and first text, small text white: `layouts_medal.py:5-7`.
- Never mirror a photo: the letters on the uniform turn around. `hud-spec.md:386`.
- Below about 1500 px on the long side the photo looks soft. `hud-spec.md:21`.

## Motion
Video only: 30 frames each second, 20 s (`vid.py:48`, `hud.py:18`). Rule: `hud-spec.md:263`.
- **Entry:** fast start, soft end: `1 − (1 − x)³` (`vid.py:46`, `hud.py:23`). Order: glows, grid, slashes, labels, logo, athlete, hero, name, card, category, hashtag, cheer, footer. All is there at about 6 s in v1 (`hud-spec.md:276-298`) and 6 to 9 s in v2. Rule.
- **Kinds of entry in v2:** fade, slide, wipe, slidewipe, pop, rise, zoomfade (`hud.py:133`). Letters come one by one, 0.035 to 0.05 s apart. Rule: `hud-v2-deltas.md:33`.
- **After the entry:** slow zoom of 6% (5% for a full photo), slash drift, crosshair drift, a scan line each 5 s, a light over the card each 4 s, cheer pulse at 9, 13 and 17 s. `vid.py:288`, `hud.py:278`, `layouts.py:228`. Rule.
- **When the hero lands (v2):** a flash and 0.3 s of shake, `hud.py:298-304`. Rule, v2.
- **Story W** adds streaks, a moving target, small marks, side ticks, a text strip and a clock: `layouts_medal.py:101`. Choice.

## Effects
**Off, unless the request asks for them.** Rule: `hud-spec.md:371`. They never touch text, the logo or the face: `hud-spec.md:372`.

| Effect | Where | Notes |
|---|---|---|
| Glitch: shifted bands, red and blue apart, scan lines | v1 still `compose_still.py:52-85` | 1 switch |
| VHS: glitch in bursts, streak grain, moving band, bottom noise | v1 video `vid.py:252` | Never on y 460–860 for the moving band |
| Code rain, blue, never green | v1 video `vid.py:235` | Behind the athlete |
| Glitch, v2 | `layouts_bronze.py:30` | The caller gives the face, the bands and the forbidden boxes |

With an effect on, first name and place go from Light to Regular: `vid.py:165`, `layouts_bronze.py:27`. Rule: `hud-spec.md:348`.

## Logo
Always pure white, never with an effect, always in pass 2. v1 takes a PNG and makes it white (`vid.py:146`). v2 draws `assets/shomen-logo.svg` (`logo.py:26`). Width 250 in a story, 196 to 200 in a square, 212 for a full photo, 176 on the tiles. Rule: `hud-spec.md:368`; the widths 212 and 176 are choices.

## Where the specs and the code disagree
Nothing is repaired here. "Newer" does not mean "right": Pedro decides.

| # | Spec or README | Code |
|---|---|---|
| 1 | Effects are off by default (`hud-spec.md:371`, `README.md:30`) | On by default in the bout layouts `layouts_bronze.py:26`; always on in the tiles `layouts_portugal_tiles.py:175` |
| 2 | Effects can never touch text (`README.md:29`) | v2 has text in pass 1: ID labels `layouts.py:130`, `layouts_bronze.py:215`, tile status `layouts_portugal_tiles.py:65` |
| 3 | Text is not displaced (`hud-spec.md:328`) | The v2 shake moves the full frame, text too: `hud.py:304` |
| 4 | Logo between y 260 and 1600 (`hud-spec.md:55`) | y 72 in Story W `layouts_medal.py:222`, y 60 in the tiles story `layouts_portugal_tiles.py:58` |
| 5 | Square: logo, name, hero between y 135 and 945 (`hud-spec.md:62`); but its own map puts the logo at 40 (`hud-spec.md:216`) | Logo at y 44 to 52: `layouts.py:367`, `layouts.py:413` |
| 6 | The photo fade ends above the name (`hud-spec.md:244`) | v1: fade ends at 1175, name starts at 1122 `vid.py:103`, `vid.py:167`. Story A: 1160 and 1112 `layouts.py:250`, `layouts.py:280` |
| 7 | Feed portrait is 1080×1350 (`hud-spec.md:46`) | 1080×1440 `layouts_medal.py:39` |
| 8 | Square: cheer 84, hashtag 40 (`hud-spec.md:102`); its own map says 56 and 34 (`hud-spec.md:222`) | 58 and 34, 62 and 34 `layouts.py:402`, `layouts_bronze.py:240` |
| 9 | Hero 150 (`hud-spec.md:99`); Variant R still says 168 (`hud-spec.md:178`) | 150 `vid.py:152` |
| 10 | Category tab 230 wide (`hud-spec.md:146`) or 256 (`hud-spec.md:107`); bar 72–84 high | 256 and 72 in v1 `vid.py:188`; 256 and 68 in v2 `layouts.py:189`; 210 and 50 in Story C `layouts_bronze.py:158` |
| 11 | Place 34 (`hud-spec.md:105`) | 28 in v2 `layouts.py:186` |
| 12 | Footer 15, labels in free zones 14–15 (`hud-spec.md:109-111`) | 14 and 13 in v1 `vid.py:211-212`; down to 11 in v2 `layouts.py:378` |
| 13 | Geist Mono for numbers only (`hud-spec.md:369`) | Also for words: `layouts.py:124`, `layouts_portugal_tiles.py:123` |
| 14 | Only the listed elements (`hud-spec.md:367`) | Story W adds a moving target, marks, a text strip `layouts_medal.py:101`; tiles, full photo, bronze and silver are in no spec |
| 15 | Bands of at most ±24 inside the card, and no glitch in the last 1.5 s (`hud-spec.md:338`) | v2: ±90 everywhere `layouts_bronze.py:65`. v1: thin bands can come until the end `vid.py:255` |
| 16 | Square split has the athlete at the right (`hud-spec.md:227`) | At the left `layouts.py:414` |
| 17 | The v2 logo comes from `logo_mask_raw.png` (`hud-v2-deltas.md:18`, `v2-hud/runbook.sh:3`) | From the SVG `logo.py:7`, which `setup.sh` does not copy |
| 18 | `T()` and `F()` refuse Thin and ExtraLight (`README.md:28`) | Only `T()` does. `F()` takes any file name `vid.py:33` |
| 19 | The fonts are not in the bundle; get them with npm (`hud-spec.md:123`, `swiss-spec.md:64`) | They are in `fonts/`; `setup.sh` copies them `setup.sh:9` |
| 20 | The still is `shomen-<athlete>-<WHEN>.png`, with `-glitch` for effects (`hud-spec.md:256`, `hud-spec.md:352`) | Always `shomen-still.png` `compose_still.py:93` |
| 21 | The specs name files `shomen-glitch-post.md`, `shomen-glitch-engine.md`, `shomen-social-templates.md` (`hud-spec.md:7`, `swiss-spec.md:5`) | No such files here. They are `hud-spec.md`, `README-v1.md`, `swiss-spec.md` |
| 22 | The README lists only `layouts.py` for v2 (`README.md:14`) | Three more layout files and two runners |

## Swiss grid: spec only
`specs/swiss-spec.md` describes a season recap: Tomorrow type, margin 72, one space of 30 between all elements (`swiss-spec.md:37`), light skin `#F4F2EE` with red `#FF1943`, dark skin `#0E0E10` with `#FF2A5A` (`swiss-spec.md:82`, `swiss-spec.md:88`). It calls an earlier script "the template" (`swiss-spec.md:139`); that script is not in this repo. The tiles layout says "Swiss grid" in its header, but it uses the HUD colours and a margin of 64: it is HUD v2.
