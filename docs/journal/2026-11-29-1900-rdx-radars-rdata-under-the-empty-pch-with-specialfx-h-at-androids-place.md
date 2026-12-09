# 2026-11-29: #3736 (rdx) Radar's `.rdata`: under the empty `.pch`, with specialfx.h at Android's place

**Asked (the maintainer, #3736):** Radar.obj's `.rdata` at 8665c0, the last data difference that doesn't depend on
code order. Radar's 16-byte header-constant block (MAX_HORIZ_MOUSE_ACCEL, HEADER_CONST_3_6, HEADER_CONST_50,
COLMISSIONMARKER) comes ahead of RadarBlipSpriteFilenames' strings, and the original has it after them, at 86695c
(dat, docs/journal/2026-11-27-2043-dat-*). fea found that Radar.cpp in EMPTY_PCH_UNITS stopped the build matching
(`.rdata` at 866960 and four functions at 84f000-84f080, docs/journal/2026-11-29-0545-fea-*).

**Answer:** it's two causes, and fea's trial fixed only one of them. Two changes are needed together:
- Radar.cpp in EMPTY_PCH_UNITS. With specialfx.h parsed by the unit, the block's section comes after the strings.
- specialfx.h included at Android's place, after Vehicle.h and Streaming.h (Android's Radar.cpp:37-41). Our file had
  it before Maths.h, PlayerPed.h and Heli.h. With it there, COLMISSIONMARKER is defined after handlingMgr.h's two
  constants, so it comes last in the block. That was fea's 866960.

#4361's tagged Pad.h line in Radar.cpp is no longer needed. Under the empty `.pch` nothing precompiled holds
GETTIMEINMILLISECONDS or CalculateCachedSinCos. Pad.h is still needed for PC's mouse reads, so it's now an untagged line
after Game.h.

Needs the user's ruling, because it adds an entry to EMPTY_PCH_UNITS. The PR is a draft.

## Numbers (main 243b43836, `m.sh`)

| | main | Radar in EMPTY_PCH_UNITS + specialfx.h moved (A) | A, and #4361's Pad.h line dropped (C, the PR) |
|-|-|-|-|
| build.py | matches | matches | matches |
| `.rdata` in place (link7 `--compare`) | 0x47b1f (99.68%), first miss 8665c0 Radar | 0x47e72 (99.96%), first miss 896a2c TaskAnims | same as A |
| LINK 7 image bytes differ (patched) | 38,141 (36,595) | 37,429 (35,883) | 37,429 (35,883), **-712** |
| copies out of order (seq2) / own out of place | 182 / 4 | 182 / 4 | 182 / 4 (Radar's 1 / 0 both ways) |
| `.bss` (bssdump, 473 objects) | - | 0 differ | 0 differ |
| SecuROM refusals | 14 | 14 | 14 |

On main 5b06bb15b (after #4376-#4378), measured again after the rebase:

| | main 5b06bb15b | this PR |
|-|-|-|
| `.rdata` in place | 0x47b87 (99.71%), first miss 8665c0 Radar | **0x47eda of 0x47eda (100.00%)** |
| LINK 7 image bytes differ (patched) | 31,597 (30,051) | **30,885 (29,339), -712** |
| copies / own out of place | 179 / 0 | 179 / 0 |
| `.bss` | - | 0 of 473 objects differ |

So with this PR every `.rdata`, `.data`, `_rwcseg`, `_rwdseg`, `_TEXT_HA` and `.rsrc` byte LINK 7 lays out is in place;
what's left is `.text` (99.45%).

With Pad.h dropped entirely (B), Radar.cpp doesn't compile: CPad::GetPad is used at the mouse code.

No header gets a symbol. Frontend.h's comment changes, but its line count stays the same. Radar.cpp's own symbol count
moves under the other `.pch`, but its functions are the original's.

## How cl 13 places the block (black boxes, scratch `rdx/t`, `pc.py`)

The unit has a `static const` aggregate from the header (PCOL), its own `const float` (HC), a file-scope string table
`Tab`, and a function that reads all three. The game's flags were used, with /Yu of a `.pch` holding PCOL's header, and
then the same header as text (/FI).

| unit | /Yu | text |
|-|-|-|
| a1: HC, Tab, f | `.rdata`(HC, PCOL), `.data` Tab, strings | `.data` Tab, strings, `.rdata`(PCOL, HC) |
| a2: Tab, then HC | `.rdata` first | `.rdata` first (HC last defined) |
| a3: no HC | `.rdata`(PCOL) first | `.rdata` last |
| a4: a reader of PCOL defined before Tab | `.rdata` first | `.rdata` last |
| a5: Tab defined last of all | `.rdata` first | `.rdata` last |
| a6: no PCOL read | `.rdata` last | `.rdata` last |

- The unit's file-scope data sections come out in reverse order of their last-defined member, as rdl found. Inside
  the plain `.rdata` section, constants keep definition order.
- A precompiled constant that the unit reads counts as defined after everything in the unit (a5). That holds whatever
  reads it and wherever the reader is (a4). So under precompiled.h, no order in Radar.cpp gets the block after the
  strings: moving specialfx.h alone doesn't change anything there.
- The block's order inside the section needs COLMISSIONMARKER to be defined after Camera.h's and handlingMgr.h's
  constants. Android's include order gives that.

## Left / leads

- script9's #4010 FAKEMATCH (the COLMISSIONTUBE/TORUS pair) has the same cause. s9p showed that script9 parsing
  specialfx.h's definitions itself gives Android's text. That could work the same way, with script9.cpp under the
  empty `.pch`, but it wasn't tried. It's not in this claim, and it's another list entry.
- Frontend_PC.cpp's #4361 line stays. fea's E2 has numbers for it under the empty `.pch`.

## Kit

scratchpad/rdx/, backed up to ~/.cache/gtasa-maintainer/rdx/. `m.sh` is fea's, retargeted. `pc.py` and `run.sh` do a
/Yu and a text compile of a unit, and print its sections in order with their symbols. The black-box units are in `t/`.
