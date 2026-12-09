# 2026-11-28: #3751 (cpo4) census by LINK image bytes, three work packages, and Init_overlay's WeaponModelInfo.h

**Asked (maintainer, 2026-11-28):** the final build comes from the sources and the original tools only (LINK 7.0, no
order emulation; #4308 waits on it). Take a fresh census on current main of every copy out of order and own function
out of place, by cause and owner under today's rules, with the LINK 7 image bytes each block accounts for. Flag what
nothing explains and what #4332's Streaming.h move freed. Group the work into three independent packages with disjoint
files, written as ready-to-use briefs. Fix anything small and clearly backed met on the way.

**Answer:**
- **Census** on main 5770cbfca: **324 copies** out of order (seq2) in 85 objects, **13 own functions** out of place in 7,
  and **137,827 bytes** of LINK 7 image difference (135,819 patched).
- **Bytes don't follow copies.** One 16-byte copy can shift a whole object (cam2's rule), so ranked by bytes the work
  is in a handful of objects. Init_overlay had 10,694 bytes from one copy, Physical 11,198 from four, replay 10,019,
  cheat 5,488, Frontend 5,313 and Sprite 5,270 from one copy. streaming has 78 copies for 19,255 bytes.
- **Landed (this PR): Init_overlay.cpp's WeaponModelInfo.h** goes ahead of the CWeaponInfo functions, where the
  original's copy run puts CWeaponModelInfo::SetWeaponInfo. Include line only, untagged with a comment (the 12:43Z
  ruling). Same bytes.
  - Copies out of order 324 → **323**, own functions 13 = 13.
  - `.text` in place 0x40d475 → **0x41029b** (97.22% → 97.49%), objects at the original's address 798 → 799.
  - LINK 7 image **137,827 → 127,004** bytes differ (patched 135,819 → **124,996**), -10,823.
  - `.bss` the same in all 473 objects.
  - LoadHandlingData's window goes from -31..+1 to **-25..+31** (one shift of 64 fails).

## How the bytes were attributed

`imgattr.py` (kit) diffs `build.py --link-only --link7`'s compact image against the compact exe. Each differing byte
inside an object's original `.text` contribution goes to that object: the bytes a moved block shifts stay inside its
own object, since every object keeps its size. A byte of an in-place function is decoded as a rel32/abs32 site whose
original target LINK put elsewhere, and goes to the target's object (9,752 bytes).

By section, `.text` has 135,939 bytes, `.rdata` 1,753 (AEWeaponAudioEntity's and three others' layout, #3736) and
`.data` 135. About 7,800 of the `.text` bytes are outside every object's contribution: the SecuROM pass's 40 moved
functions. Where an object has several blocks, its bytes are split by copies in the owner table, which is rough. The
per-object figures are exact.

## The census (main 5770cbfca)

cen.py's classes (cpo3's kit) on seq2. They're by today's rules: `pch` is a precompiled header's copy merged at
another place (the `.pch` bounds), `own/x-hdr` is the unit's own include or parse order, `x-own` is a hold across own
functions, and then stubs, templates (`tpl`), implicit members (`imp`) and virtuals (`vt`).

| owner | copies | ≈ bytes | causes | biggest |
|-|-|-|-|-|
| precompiled header (maintainer: precompiled.h, pchx's second `.pch`) | 94 | 42,700 | pch/x-hdr 84, pch/x-own 7, pch/same-hdr 3 | Physical, Sprite, IplStore 10, entryexits 7, Camera 7, carctrl 6, script 5, script10 5 |
| unclaimed, own headers and holds | 80 | 41,100 | own/x-hdr 54, own/x-own 21, own/same-hdr 5 | streaming 22, carctrl 11, Init_overlay 1 (landed), cheat 2, pathfind SetCoors 3 (count room), cover, fluff, MemoryMgr 3 |
| stub runs | 78 | 15,300 | stub | streaming 45, script 25, phones 2, tag 2, TimeCycle 2, Frontend 1, StencilShadows 1 |
| unclaimed templates, implicit members, virtuals, held | 26 | 13,700 | tpl 9, imp 7, held 7, vt 3 | TaskAnims `??_G`, Game 4, MemoryMgr 3, Bmx 2, QuadTree 4, hud 3, Placeable `??_G` |
| own19 (AnimManager.cpp, loadingscreen.cpp) | 14 | 2,800 + 1,500 | 1 own + 2 own | AnimManager's GetAnimation hold, RenderSplash/DisplayNextSplash |
| rch (Camera.h's data block; D: carctrl, AEPedSpeech) | 11 + 18 | 1,100 + 2,000 | Camera: pch 7, held 3 (count room), own 1 | |
| ehs2/evh (EventHandler.cpp) | 3 | 370 | own/x-hdr 2, same-hdr 1 | |

**Own functions (13).** replay 5 (10,019 bytes with its 5 copies), StencilShadows 2 (1,488), loadingscreen 2 (1,483,
own19), font PrintChar (4,325), TaskAnims `~CTaskComplexPlayHandSignalAnim` (3,386 with its `??_G`), AnimManager
GetAnimation (own19) and Timer UpdateVariables (574).

**Per object, by bytes** (copies / own): streaming 19,255 (78/0), Physical 11,198 (4/0), Init_overlay 10,694 (1/0, now
fixed), replay 10,019 (5/5), cheat 5,488 (3/0), Frontend 5,313 (4/0), Sprite 5,270 (1/0), pathfind 5,018 (4/0), font
4,325 (0/1), TaskAnims 3,386 (1/1), Bmx 2,779 (2/0), AnimManager 2,779 (14/1), FileLoader_overlay 2,447 (3/0), IplStore
2,120 (11/0), cover 1,900 (1/0), carctrl 1,802 (17/0), AnimBlendNode 1,743 (3/0), fluff 1,720 (1/0), script 1,644
(32/0), ColModel 1,534 (1/0), StencilShadows 1,488 (1/2), loadingscreen 1,483 (0/2), TaskBasic 1,398 (2/0), Events
1,162, ColSphere 1,147, Camera 1,095 (11/0), MemoryMgr 1,011 (6/0). The other 58 objects have under 1 KB each. The full
table is `byobj.txt` in the kit.

**What #4332's Streaming.h move freed** (gng's measure and cen9's offsets):
- IplStore 19 → 11, pathfind 7 → 4, script7 2 → 1, CustomCarEnvMapPipeline 2 → 0.
- AnimManager's held GetAnimation is the `const char *` overload now. That hold is gone in the `.pch` (GetHashKey -1,783
  below its key), which own19 is landing.
- loadingscreen RenderSplash's gap went 4,397 → 412 (own19), and font PrintChar's went 14,989 → 11,004 (still a gap).

**What nothing explains yet:**
- **Sprite's AddTrilistIndices (5,270 bytes, one copy).** It's new here, as no earlier census ranked it. The original
  has it at the head, right after GetViewMatrix. Ours has it at the end of pass 1, ahead of the held RenderBuffered*
  run, which are its only users. sprite2d.h reaches the `.pch` only through loadingscreen.h, the list's last header. So
  the original's `.pch` had sprite2d.h's body earlier. That's a `.pch` bound in the same direction as loadingscreen's
  412 (and cen9's Rect.h lever).
- **No backed form found before:** replay's 5 own functions (own18), TaskAnims' destructor (the original's hold, hlb),
  Bmx's two virtuals (cpx), Game's four `vector<const CTask *>` copies, MemoryMgr's statics, watercannon, cover's
  CPointList(), StencilShadows' two, Collision's four matrix.h/Vector.h copies.

## Landed: Init_overlay.cpp's WeaponModelInfo.h

- **The original:** Init_overlay.obj has CWeaponModelInfo::SetWeaponInfo at 5bcf20, after CStreaming::ReadIniFile
  (5bccd0) and ahead of CWeaponInfo::FindWeaponFireType (5bcf30). Its one user is CWeaponInfo::LoadWeaponData.
- **Ours:** SetWeaponInfo came out among the copies at the unit's head (WeaponModelInfo.h was the 79th include line).
- **The change:** the include moves to just ahead of CWeaponInfo::Initialise, where the file's CWeaponInfo functions
  begin. The copy now comes out at the original's place.
- **Backing:** the original's copy run places the line, so it goes in untagged with a comment (the 12:43Z ruling).
  Nothing else in the unit reads WeaponModelInfo.h, and every own function's bytes are the same.
- **Count room:** cHandlingDataMgr::LoadHandlingData (5bd830) is the unit's only count-fragile function. It matches at
  0, and `count-windows.py --only Init_overlay --shifts -32:31` gives **-25..+31** (cen9 had -31..+1). No header
  changes, so no other unit's count moves. ControllerConfig and PedGroup don't read this file.

## The three work packages

Each package has disjoint files. They're all outside own19's, rch's and ehs2's claims and #4331's two lines.

### WP1: the precompiled header's bounds (maintainer's files)

- **Files:** src/Game/precompiled.h, tools/build.py (a second `.pch`, if ruled), tools/gen-ide.py and ide/, and
  docs. No unit's `.cpp`. A second `.pch` does change the order of the units it takes, rch's carctrl and AEPedSpeech
  among them, so tell rch before measuring.
- **Size:** 59 copies and 3 own functions, about **39,200 bytes**, in Physical, Sprite, font, IplStore, AnimBlendNode,
  ColModel, TaskBasic, Events, ColSphere, Collision, entryexits, script10, WeaponInfo, fluff, cover, watercannon,
  AnimBlendUpdate, FileLoader, script4/5/11, StencilShadows and Placeable.
- **Levers:**
  1. **pchx's second, maths-free `.pch`** for 17 units: measured at copies -24 and own -1 (font), with the same
     bytes, `.bss` and `.data`. It needs the maintainer's ruling: it's a build mechanism, close to per-file flags.
     Not measured yet: the LINK 7 image, and carctrl's and AEPedSpeech's count rooms.
  2. **sprite2d.h's body earlier in the `.pch`:** Sprite's 5,270 bytes from one copy, and loadingscreen's 412-byte
     gap point the same way. Price it as gng priced Streaming.h: every unit's order, count windows and `.bss`.
  3. **Rect.h earlier** (cen9's lever 5): IplStore's 8 CRect copies, QuadTree, font.
- **Brief:** "Start on main. Measure option 1 as pchx did, plus `build.py --link-only --link7`, bssdump.py and
  `count-windows.py --shifts -32:31` on carctrl and AEPedSpeech. Then price levers 2 and 3 as single moves in
  precompiled.h (gng's E1/E2 method: every unit's order, the count windows, `.bss`). Report each option's copies, own
  functions and image bytes for the maintainer's ruling. Land nothing in tools/ without that ruling. Stay off
  loadingscreen.cpp and AnimManager.cpp (own19)."
- **Estimate:** 24-35 copies, 1-3 own functions, 15-25 KB of image (Physical's 11 KB alone if it follows the second
  `.pch`).

### WP2: streaming.obj, script.obj and the stub runs

- **Files:** src/Game/Renderer/streaming.cpp, src/Game/Control/script.cpp, phones.cpp, tag.cpp, TimeCycle.cpp, and
  config/functions.csv (stub names only, with the maintainer's ruling). No shared header: streaming's own-header
  copies are moved by its own include lines.
- **Size:** 118 copies, about **21,000 bytes**. streaming has 78 (45 in stub runs, 22 own/x-hdr, 11 pch) and script
  32 (25 stubs).
- **Levers:**
  1. **streaming.cpp's include lines from the original's copy runs** (the 12:43Z ruling: untagged with a comment).
     The 22 own/x-hdr rows are population.h ×7, General.h ×3, World.h ×2, cheat.h ×2, ColModel.h, Entity.h,
     LoadMonitor.h, Wanted.h, zones.h, ClumpModelInfo.h, PopCycle.h and Vehicle.h. inc5's uc.py or uil2's trypar.py
     builds every single move of a line in a few minutes.
  2. **The stub names** stb/stb2 found (docs/journal/2026-11-27-1540-stb2-*: EmptyStreamingFunction1-3,
     nullsub_212, script's 463530/4634f0/4650e0 and nullsub_236-238's 29 copies). A name lands only where the DWARF
     gives one. The rest are the maintainer's to rule.
- **Brief:** "Start on main. Run trypar.py over streaming.cpp's and script.cpp's include lines, measured by seq2 and
  per object. Land the moves the copy runs back, with all gates, count-windows on any count-fragile unit reached,
  and bssdump. Then list the stubs, each with the DWARF's evidence or 'no backed name', for the maintainer. Don't touch
  precompiled.h (WP1)."
- **Estimate:** 10-25 copies from include lines, about 5-10 KB. The stubs' 70 copies and about 12 KB wait on rulings.

### WP3: unit-side holds and big-span single copies

- **Files** (unit `.cpp`s only, no shared header): cheat.cpp, FileLoader_overlay.cpp, Frontend.cpp, replay.cpp,
  MemoryMgr.cpp, handy.cpp, Game.cpp, Ped.cpp, script12.cpp, 2dEffect.cpp, Entity.cpp, AEAmbienceTrackManager.cpp,
  AEWMADecoder.cpp, AEStaticChannel_PC.cpp, AEDataStream.cpp, ModelInfo.cpp, TaskGoTo.cpp, TaskCar.cpp, pickups.cpp, PC_PlantsMgr.cpp,
  QuadTree.cpp, hud.cpp, carai.cpp, Timer.cpp, TaskAnims.cpp and Bmx.cpp.
- **Size:** 70 copies and 7 own functions, about **39,700 bytes**: cheat 5,488, Frontend 5,313, replay 10,019,
  TaskAnims 3,386, Bmx 2,779 and twenty smaller.
- **Levers:**
  1. **Init_overlay's pattern** (this PR): an overlay unit, or one whose original came from several files, takes a
     header's include at the section where the original's copy run has its copy. FileLoader_overlay's 3 copies
     (2,447) are the next of that kind. Its `.pch` row (SetArrayBase) belongs to WP1, but its two template rows are
     the unit's.
  2. **libGTASA's definition order** (dfp's defdie.py) for the x-own rows: cheat's SetOrientation (held in the
     original, not in ours, hld5), Frontend's GETTIMEINMILLISECONDS and CMousePointerStateHelper(), script12's
     IsCamTrackScriptRunning, 2dEffect's CEffectUserList() and AEAmbienceTrackManager() (the hold-steering leads,
     which are FAKEMATCH if invented).
  3. **hld5's sim.py** on current IL, before any build, for every row.
  - Ped.obj's rows are Ped.h's own include order. That's a shared header: inc3 and cpo3 found that moving its audio
    includes holds 131 own functions elsewhere. Ped.h is out of this package unless every reader is measured.
- **Brief:** "Start on main. For each object, highest bytes first, read the original's order against ours
  (pk.py/byobj.txt in cpo4's kit), predict with sim.py, and try only definition-order moves and include lines the
  original's layout or libGTASA's DWARF backs. A hold steered by an invented call is FAKEMATCH and needs a cleanup
  issue, so report it rather than land it. One PR per few units, with all gates and bssdump, and count-windows for any
  count-fragile unit (none of these is, but check `--reads`). replay, TaskAnims and Bmx have no backed lever so far
  (own18, hlb, cpx): give them a time box."
- **Estimate:** 8-20 copies and 0-2 own functions, about 8-20 KB, mostly cheat and Frontend.

**Outside the packages:** about 30 copies and 7,100 bytes. pathfind's SetCoors (3 copies, about 5 KB) waits on
PedGroup's and Stats' count room (pgw's plan). The rest are single precompiled copies in count-fragile or claimed units.

## Kit

scratchpad/cpo4/, backed up to ~/.cache/gtasa-maintainer/cpo4/:
- `measure.sh` (gng's: build, seq2, compare, LINK 7 image, bssdump, relink);
- `imgattr.py` (LINK image bytes by object);
- `cen.py`/`owners4.py` (census by cause and owner);
- `pk.py` (package totals) and `byobj.txt` (the per-object table);
- `gates.sh`.

Gates: see the pull request.
