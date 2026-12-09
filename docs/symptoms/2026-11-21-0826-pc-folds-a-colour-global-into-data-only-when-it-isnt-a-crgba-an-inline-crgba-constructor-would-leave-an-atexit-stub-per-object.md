# PC folds a colour global into .data only when it isn't a CRGBA: an inline CRGBA constructor would leave an atexit stub per object

Family: data

**Symptom:** PC has some constant colour globals as plain `.data` with no initialiser: specialfx.cpp's
`C3dMarkers::m_colDiamond` (8d5d88, `ffffffff`), mblur.cpp's `drunkColor` (8d5d60, `808080ff`, never read) and
skidmarks.cpp's four `SKID_COLOR_*` (8d5d78-8d5d87). It initialises others at run time:
`CTimeCycle::m_BelowHorizonGrey` (84e7b0) and `CPlantMgr::m_AmbientColor` (850910) push their four bytes and call
`CRGBA::CRGBA` (7170c0), then `atexit` the bare-`ret` destructor. libGTASA has every one of them as a `CRGBA` in `.bss`
with a dynamic initialiser. That raised two questions: what decides which way a global goes, and could a constructor
inline in color.h, with 7170c0 as its COMDAT copy, give both (#3534's lead, #3687's)? crT tested minimal files with
cl 13 at the build's flags (`/O2 /Gy /GX /MT`, via `logging-cl.py /FAs`), using an `RwRGBA` base and Android's
`CRGBA() {}`, `CRGBA(r, g, b, a)` and `~CRGBA() {}`:

| definition | constructor | cl 13 gives |
|---|---|---|
| `CRGBA x(255, 255, 255, 255);` (also `static`, `const`, a static member, `= CRGBA(...)`) | out of line (ours, PC's 7170c0) | `.bss`. `_$E` pushes the bytes, calls the constructor and `atexit`s the destructor. `const` changes nothing. |
| the same | inline, with `~CRGBA() {}` | `.data` (a `const` one too, not `.rdata`), laid out after the file's plain `.data`. `_$E` is still there as `push $Ed; call _atexit; pop ecx; ret`, one per object. The constructor's COMDAT is emitted anyway. |
| the same | inline, no destructor | `.data`, no initialiser at all |
| `CRGBA x(g, 0, 0, 255);`, `g` an extern | inline | partial: the constant bytes go into `.data`, and `_$E` stores only `g` and `atexit`s |
| `RwRGBA x = {255, 255, 255, 255};` | none (an aggregate) | `.data` in definition order, no initialiser. An unreferenced `static` one is kept. |
| `const RwRGBA x = {...};` | none | `.rdata`. Dropped if nothing reads it. If something does, it's kept even when every read folds to an immediate. |
| `RwRGBA x = {g, 1, 1, 255};` | none | `.bss`, and `_$E` makes four byte stores |

An inline constructor is also inlined at every call form PC has: a by-value temporary (`SetColor(CRGBA(0, 0, 0, 255))`,
the form of 7170c0's callers), a `const &` temporary, `*p = CRGBA(...)`, a named local, and 88 calls in one function.

Checked against the exe, the inline-constructor model fails three ways. (1) The 257 direct calls to 7170c0, from 32
units (Frontend 67, hud 65, Radar 34, specialfx's own Render2DFXs 10, and so on), would all be in-place stores. (2) The
folded colours have no initialiser at all. The whole `.CRT$XCU` table (8a3ea0-8a5a80) has only two `_$E` that call
7170c0 (TimeCycle's and PlantsMgr's). Its only stub-only `atexit` entries are the 13 decompiling.md already lists
(gColourTop/Bottom, ms_colourTop/Bottom, CFont's two, ...). mblur.cpp's (one header float), skidmarks.cpp's (six header
floats) and specialfx.cpp's (six header floats and one array) have nothing for a colour. (3) A folded object would be
laid out after the file's plain `.data`, but m_colDiamond is the first thing in specialfx.cpp's `.data`, ahead of
`TrafficLightsSide`/`Up`/`Indices` (8d5d8c on), which Android defines later (its specialfx.cpp:61 against :967). libGTASA
backs none of it either: the constructor is defined only out of line (color.cpp:8, `_ZN5CRGBAC2Ehhhh`, no
`DW_AT_inline`, no inlined copy).

**Try:** what decides it is the initialiser's form, not `const` and not `static`. A colour PC keeps as static data with
no `.CRT$XCU` entry is a destructor-less aggregate in PC's text: write it `RwRGBA x = {r, g, b, a};`. A static member
is declared `RwRGBA` in its header, with the note WaterLevel.h and PostEffects.h already carry (decompiling.md's
`m_WaterFogCol` row; #3510). This is PC's own text against mobile's, the RV class of the 2026-11-20 19:15Z ruling
(#3296), not a new tag. A CRGBA global that calls 7170c0 stays a `CRGBA x(r, g, b, a)`. What it unblocks:
- **m_colDiamond:** `static RwRGBA m_colDiamond;` in specialfx.h, with `RwRGBA C3dMarkers::m_colDiamond = {255, 255,
  255, 255};` defined first among specialfx.cpp's `.data`. Its one reader (`a = m_colDiamond.alpha`, 726d8c) reads
  the same either way. specialfx.h is in precompiled.h, so that's the maintainer's call (#2746). Defining a static
  member that's already declared costs no symbols (crO).
- **drunkColor:** `static RwRGBA drunkColor = {128, 128, 128, 255};` in mblur.cpp. It's a file-only change, but the
  rest of mblur.cpp's `.data` (8d5d50-8d5d5f, and the `01` at 8d5d64) is still unidentified (datH, #3687).
- **The RV-noted `RwRGBA` locals and p3c's four CRGBA locals** (CreateSkinnedClump, glass, HeatHazeFX,
  Skidmarks::Render, #3489/#3534): nothing changes. A color.h with the constructor inline would turn all 257 calls into
  stores and would also fold TimeCycle's and PlantsMgr's globals, so it isn't backed and it isn't byte-identical. It was
  never landed, so its count cost wasn't measured. color.h is read by precompiled.h too, through specialfx.h and
  PC_PlantsMgr.h.

Raw: `~/.cache/gtasa-pc/research/crT/repro/` (t1-t7 and their listings), `xcu.txt` (the initialiser table with each
entry's unit), `cat.py` (zsrv's machine).

**Landed (datI, #3694):** mblur.cpp's `bool CMBlur::BlurOn = true;` and `static RwRGBA drunkColor = {128, 128, 128,
255};` (mblur.cpp:17 and :27, with an RV note) fill 8d5d5c-8d5d63 in definition order, from one data row of 8 bytes
on `BlurOn`. cl 13 pads the 1-byte bool to 4 ahead of the 4-byte aggregate, so drunkColor lands at 8d5d60 as the exe
has it. The unread `0, 1, 2, 0, 2, 3` ahead of them (8d5d50) and the `1` after (8d5d64) have no name in libGTASA or
Android and stay in asm. m_colDiamond is still the maintainer's (specialfx.h is in the precompiled header).
