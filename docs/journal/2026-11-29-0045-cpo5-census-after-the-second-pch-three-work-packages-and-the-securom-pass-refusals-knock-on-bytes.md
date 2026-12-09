# 2026-11-29: #3751 (cpo5) census after the second `.pch`, three work packages, and the SecuROM pass's refusals as knock-on bytes

**Asked (maintainer, 2026-11-28):** the final build comes from the sources and the original tools only (LINK 7.0, no
order emulation; #4308 waits on it). Take a fresh census on current main (after #4345, #4346 and #4347) of every copy
out of order and own function out of place, by cause and owner, with the LINK 7 image bytes each block accounts for.
Give the 9 own functions with their causes, say what #4346's second precompiled header freed or moved, and flag what
nothing explains. Then write three independent work packages (disjoint files, each with a backed lever and an
estimate) as ready-to-use briefs for the maintainer's agents wp4/wp5/wp6.

**Answer:** on main 976d19b1c:
- **230 copies** out of order (seq2) in 71 objects, and **9 own functions** out of place in 4 objects;
- **88,842 bytes** of LINK 7 image difference (**85,938** patched);
- `.text` 0x4184ea of 0x42afd9 in place (98.25%), and 812 of 883 objects at the original's address;
- `.rdata` 0x47b1f in place (99.68%), 340 of 341 objects. The first one off is now Radar.obj's 8665c0, since #4347
  fixed AEWeaponAudioEntity's and carctrl's;
- `.data` and every other section are 100%, and the build `matches` before and after the LINK 7 link.

Nothing in src/ changed. This entry is docs only. On #3751: the census [7247661938](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7247661938), and the briefs WP4 [7247667882](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7247667882), WP5 [7247668144](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7247668144) and WP6 [7247668382](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7247668382).

## Method

This is cpo4's kit (docs/journal/2026-11-28-1800-cpo4-*), run unchanged except for two additions:
- `measure.sh`: a full build, seq2, `link7.py --compare`, `build.py --link-only --link7`, bssdump, and an ld relink;
- `imgattr.py` on LINK 7's compact image against the compact exe;
- `cen.py` for the causes;
- **mkbyobj.py** (new): it relabels a `pch` row in an EMPTY_PCH_UNITS unit as `epch` and one in a NO_PCH_UNITS unit
  as `npch`. With no real `.pch`, such a header's copies follow the unit's own parse order, not a `.pch` offset, so
  the lever is different;
- **refused.py** (new): see the next section.

## New: the SecuROM pass's refusals are other objects' bytes

`build.py --link-only --link7` prints `the SecuROM pass can't rewrite X: the pass's bytes differ from the compact
exe's` for **36 functions** (44 lines). A refused function keeps its plain cl bytes instead of the original's
re-encoded form, so its whole body differs, not just the dword that changed.
- The reason is that its call targets moved. refused.py decodes every rel32 call or jump in the original's body and
  finds a moved target for 30 of the 36.
- The bytes therefore belong to the **callee's** object. imgattr.py charges them to the caller's object as "other".
- That's why ColModel (1,222 bytes) and gangwars (659) show image bytes with no copy out of order:

| refusals' bytes | owner (the moved callee's object) |
|-|-|
| 2,006 | MemoryMgr (CMemoryMgr::Malloc/Free, shifted by its held GetMemorySize trio and CStack copies): ColModel's CCollisionData::Copy 996 and AllocateData 231, pathfind's 652+14, record's 113 |
| 1,121 + 619 | streaming: its own refused functions (40a150, 40b4f0 and others), replay's, script10's, script11's and record's, plus gangwars 444530 (619), whose moved callee is `random` (AEGlobalWeaponAudioEntity's copy, which sits in streaming's run at 407180) |
| 613 / 441 / 298 | replay's, script's and pathfind's own callees |
| 698 | no moved callee (script's 4650a0/4650f0, replay's 45ef20, streaming's 407610/4080f0, Physical's 4072e0): it's in the unit's own shifted run |

So **MemoryMgr's 6 copies are worth about 3,000 bytes, not 1,017**. It's the cheapest bytes-per-copy block left
outside streaming. Another 6,579 bytes sit outside every object's contribution, in the area of the SecuROM pass's
moved bodies, and they follow the same callees.

## The census (main 976d19b1c)

By cause. Bytes are each object's image bytes split over its rows by copies, so they're rough, while the per-object
figures are exact:

| cause | copies | ≈ bytes | biggest |
|-|-|-|-|
| own/x-hdr (a non-precompiled header's copies, the unit's include order) | 60 | 10,500 | streaming 13, carctrl 8, IplStore 6, AnimManager 4, Collision 2, carai 2, phones 2 |
| pch/x-hdr (a precompiled body merged at another place) | 57 | 16,400 | entryexits 7, Camera 7, streaming 5, script10 5, replay 4, carai 3, script 3 |
| stub (they follow a ≤16-byte own function's place) | 30 | 11,800 | streaming 18, script 4, phones 2, AnimManager 2, TimeCycle 2, Frontend 1, StencilShadows 1 |
| own/x-own (a hold across own functions) | 16 | 8,600 | MemoryMgr 3, script12 2, AEDataStream 2, Frontend 2, script, AEAmbienceTrackManager, Placeable, cover |
| held (they follow an own function's hold) | 15 | 1,200 | AnimManager 5, QuadTree 4, Camera 3, hud 3 |
| pch/x-own | 12 | 9,800 | streaming 6 (RequestAnimations), script 2, pathfind (RemovePathRegion), Sprite (AddTrilistIndices), QuadTree, AEUserRadioTrackManager |
| **epch/x-hdr** (precompiled in other units, here the unit's own text under the empty `.pch`) | 10 | 1,450 | IplStore 3 (CMaths::Min, CVector(), CVector2D(CVector)), carctrl 3, script11 2, Collision 1, Physical 1 (CMatrix::Rotate) |
| tpl / imp / vt (templates, implicit members, virtuals) | 19 | 11,500 | Game 4 and MemoryMgr 3 templates; `??_G`/`??_E` in replay, AEStaticChannel_PC, AEWMADecoder, Placeable, TaskAnims, watercannon; Bmx 2 |
| own/same-hdr, pch/same-hdr | 9 | 5,300 | pathfind SetCoors 3, specialfx 2, ColSphere, EventHandler, Entity, PC_GrassRenderer |
| npch (AnimBlendNode, in NO_PCH_UNITS) | 3 | 1,700 | CompressQuaternion ×2, InitSlerp |

By object, highest bytes first (bytes, copies/own; the refusals moved as above): streaming 19,885 (42/0), replay
10,020 (5/5), Frontend 5,313 (4/0), Sprite 5,271 (1/0), pathfind 4,355 (4/0), TaskAnims 3,386 (1/1), MemoryMgr ≈3,023
(6/0), Bmx 2,779 (2/0), cover 1,900 (1/0), AnimBlendNode 1,743 (3/0), carctrl 1,689 (11/0), script 1,638 (11/0),
StencilShadows 1,488 (1/2), ColSphere 1,147 (1/0), Camera 1,105 (11/0), handy 955, Events 922, Placeable 877,
QuadTree 788, Game 782, script12 765, 2dEffect 680, watercannon 679, AEWMADecoder 654, Physical 605, Timer 574 (0/1),
script10 563 and AnimManager 537 (14/0). The other 40 objects have under 450 bytes each. The full table is
`byobj.txt` in the kit.

### The 9 own functions

| object | functions | ≈ bytes | cause | state |
|-|-|-|-|-|
| replay | RestorePlayerInfoVariables, RestoreStuffFromMem, FinishPlayback, PlayBackThisFrameInterpolation, FastForwardToTime | 10,020 (with its 5 copies and 613 of refusals) | ours holds all five to the end of pass 1, after PlayReplayFromHD; the original writes them in place. CPlayerPedData's implicit `??4` (45c4b0, a SecuROM "moved" function) is the one copy in the run | own18 and wp3 tried 61 positions; no backed form |
| StencilShadows | the two unnamed 711160/7111f0 | 1,488 | held after RemoveStencilShadow; AreStencilShadowsEnabled's copy follows the nullsub_449 stub | stub identity (cpx's case) |
| TaskAnims | ~CTaskComplexPlayHandSignalAnim | 3,386 (with its `??_G`) | the original holds it, ours doesn't (hlb) | implicit/virtual, no backed form |
| Timer | UpdateVariables | 574 | the whole object; pchy's t4 `.pch` | the `.pch` (WP6's "Timer.h later" thread) |

### What #4346's second `.pch` freed and moved

- **Freed** (wp1 and cen10's figures, confirmed here): Physical 10,768 → 605, font 3,584 → 0 (own PrintChar in
  place), fluff 1,846 → 0, TaskBasic 1,746 → 0, WeaponInfo 415 → 0, IplStore 2,066 → 412, Collision 663 → 349, and
  ColModel's shift → 0. ColModel's 1,222 bytes left are MemoryMgr's refusals.
- **Moved:**
  - the 16 units' remaining rows aren't `.pch` merges any more. They're the unit's own parse order (the 10 `epch`
    rows). Their lever is an include line or nothing, never precompiled.h;
  - carctrl 430050's room is now -32..+3 and AEPedSpeech 4e4840's -32..+29 (wp1).
- **Not touched:** loadingscreen and AnimManager's bounds (aud135), and every `.bss` (bssdump: the same in all 473
  objects).

### What nothing explains yet

1. **IplStore's three `epch` copies** (CMaths::Min, CVector(), CVector2D(const CVector &), original 404330-404360):
   - the original has them after the CRect run and CIplStore::GetSize (404190-404320);
   - under the empty `.pch`, Vector.h and Maths.h are parsed before Rect.h whatever the include order, so no include
     line can put them there;
   - Physical's CMatrix::Rotate, Collision's operator/ and carctrl's CMatrix::GetUp are the same kind;
   - so these units' original `.pch` held the maths headers but not the ones after them. That's pchx's "maths-free"
     shape the other way round. It's evidence for WP6, not WP4.
2. **Radar.obj's `.rdata` at 8665c0** is now the only `.rdata` object off its address (340 of 341). rdt's #4347 left
   it for a verdict.
3. **The compact image's extra 2,904 bytes over the patched one.** The refusals explain 5,803 bytes in both, but
   not why the compact image is worse by exactly that amount. Not measured further.
4. **Already proven blocked under today's model** (zsrv, 2026-11-28, #3750):
   - streaming's RequestAnimations: rqa. The only working form is an invented hold, FAKEMATCH, worth 19,449 bytes
     (89,953 → 70,504), for the maintainer;
   - pathfind's RemovePathRegion: pcb B. The original waits outside the P/F/S model;
   - cover's CPointList(): pcb C. It needs both the `.pch` gap and a `??_H` user;
   - AnimBlendNode's InitSlerp: pcb D;
   - handy, AEStaticChannel_PC, AEWMADecoder, 2dEffect and AEAmbienceTrackManager: anc E-G;
   - Sprite's AddTrilistIndices: wp1, no list move.

## The three work packages

Their files are disjoint, and none of them touches streaming.cpp, replay.cpp, Sprite.cpp, pathfind.cpp or cover.cpp.
Those are the maintainer's decisions (below).

### WP4: include lines for own-header copies (own/x-hdr, own/same-hdr)

- **Files** (unit `.cpp`s only):
  - empty-`.pch` units: carctrl.cpp, IplStore.cpp, Collision.cpp, AnimBlendUpdate.cpp;
  - normal units: carai.cpp, phones.cpp, Ped.cpp, TaskGoTo.cpp, TaskCar.cpp, pickups.cpp, Heli.cpp, script3.cpp,
    script7.cpp, TaskAttack.cpp, PC_PlantsMgr.cpp, taskallocator.cpp, Stats.cpp, Entity.cpp, PC_GrassRenderer.cpp
    and script10.cpp (its VehicleModelInfo.h row only).
  - Not PedGroup.cpp (5f8180's room is -1..+2), EventHandler.cpp (4c2610's narrow window, ehs2/evh) or streaming.cpp.
- **Size:** about 40 copies and 4-5 KB of image:
  - carctrl's 8 own rows: TaskTimer.h ×2, TaskGoTo.h, Debug.h, ColModel.h ×2 and General.h ×2. Its 1,689 bytes come
    with about 1,300 of other objects' references to it;
  - IplStore's 6: Ped.h's GetPedState and the four CPools getters after Streaming.h's run in the original, plus
    Placeable.h's CSimpleTransform::GetTranslate;
  - Collision's ColLine.h and Placeable.h, AnimBlendUpdate's 2, carai's General.h and TaskPolice.h, phones' and
    script's Pad.h, Ped's PedIntelligence.h ×2, and one each in the rest.
- **Lever:** the original's copy run places the line: an include line fitted to it goes in untagged with a comment
  (the 12:43Z ruling, as in #4337, #4344, #4345 and #4347). In an empty-`.pch` unit every header is the unit's own text,
  so the copy run is the parse order itself. A row is copies-only if the header's first own copy sits at that place in
  the original's run (aud136's grading).
- **Brief:** "Start on fresh main. Claim the files on #3751 first and re-read the thread; aud138 is auditing #4347
  (carctrl.cpp's record.h), so coordinate with it before touching carctrl.cpp. For each unit, highest bytes first,
  read the original's copy run against ours (cpo5's byobj.txt and seq2's s2_base.json) and build every single move of
  the row's include line (inc5's uc.py or uil2's trypar.py). Keep only moves that put the row in place with no own
  function moving and no other row regressing. Grade each line copies-only against the original's bytes. Measure seq2,
  `link7.py --compare`, the LINK 7 image with imgattr, and bssdump. Run `count-windows.py --shifts -32:31` on carctrl
  (42f3c0, 430050) and on any count-fragile unit `--reads` names. Open one PR per few units with every gate. Don't
  touch a shared header. The maths rows (`epch`: CMaths::Min, CVector(), CMatrix::Rotate and the like) can't be
  reached by an include line, so leave them for WP6."
- **Estimate:** 20-30 copies, 2-4 KB of image. carctrl and IplStore are about half of it.

### WP5: holds by definition order (own/x-own, held, tpl/imp/x-own) and MemoryMgr's knock-on

- **Files** (unit `.cpp`s only): MemoryMgr.cpp, Frontend.cpp, script12.cpp, AEDataStream.cpp, Placeable.cpp,
  watercannon.cpp, QuadTree.cpp, hud.cpp, Game.cpp, script.cpp (its LoadMonitor.h hold only, not the stubs), and,
  time-boxed, TaskAnims.cpp and StencilShadows.cpp.
- **Size:** about 30 copies and 1-3 own functions, about 13 KB:
  - MemoryMgr about 3,000 bytes with the refusals (GetMemorySize ×3 held in the original, and CStack<int,16>'s three
    template copies);
  - Frontend 5,313 (GETTIMEINMILLISECONDS and CMousePointerStateHelper(), plus one stub);
  - script12 765 (IsCamTrackScriptRunning ×2);
  - Placeable 877 (CMatrixLinkList() and `??_G`);
  - QuadTree 788 (InSector's 4-copy hold, CRect::DoesIntersect);
  - watercannon 679, AEDataStream 240 (ISequentialStream()/IStream()), hud 36 (IsInRange10To15's hold) and Game 782
    (std::allocator<const CTask *>'s 4 copies);
  - TaskAnims 3,386 (the destructor) and StencilShadows 1,488 (two own functions), time-boxed.
- **Lever:** libGTASA's definition order (dfp's defdie.py) where libGTASA has the unit, predicted with hld5's sim.py on
  an il-dump before any build. A hold the original has and ours lacks can come only from a backed order. A steering
  call, a dead reference or `if (0)` is an invented hold construct: FAKEMATCH under #4323, so report it with its byte
  value rather than land it.
- **Brief:** "Start on fresh main. Claim on #3751 first, re-read, and check #3750 for zsrv's earlier outcomes on these
  units (hld3, hld5, imp, cpx, hlb). For each object, highest bytes first, read the original's order against ours,
  il-dump the unit and run sim.py on libGTASA's definition order. Build only the orders sim.py predicts put the object
  in place, and land a definition-order move only with libGTASA's DIE lines (or Android's text) in its comment. Start
  with MemoryMgr: its moved Malloc/Free callees cost about 2 KB of refused SecuROM functions in ColModel, pathfind and
  record, so check those objects' bytes in imgattr after each try. Then Frontend, whose rows are Timer.h's and Pad.h's
  `.pch` holds (cen10: no single move helps). If a `.pch` offset decides a row, write it down for WP6 and go on. Give
  TaskAnims and StencilShadows an hour together, as own18/hlb/cpx found no backed lever. Measure as WP4, with
  count-windows on any count-fragile unit `--reads` names. Open one PR per few units with every gate."
- **Estimate:** 8-15 copies and 0-1 own functions, 4-8 KB. MemoryMgr and Frontend are most of it.

### WP6: the original's precompiled header (the maintainer's files, measure first)

- **Files:** src/Game/precompiled.h, src/Game/Collision/CompressedFloat.h, src/Game/Animation/AnimBlendSequence.h,
  tools/build.py (EMPTY_PCH_UNITS / NO_PCH_UNITS, only with the user's approval), and docs. No unit `.cpp`.
- **Size:** the precompiled rows are 85 copies and about 30 KB: pch/x-hdr 57, pch/x-own 12, epch 10, npch 3,
  pch/same-hdr 3. They include entryexits 7, Camera 7, script10 5 and replay 4. The backed leads cover about 10 copies
  and 3-4 KB.
- **Levers:**
  1. **CompressQuaternion and DecompressQuaternion are defined in CompressedFloat.h** (libGTASA's DWARF,
     CompressedFloat.h:104/:112; pcb's D2). Ours has them in AnimBlendSequence.h. Putting them in their own header puts
     their copies ahead of DecompressAnimTranslationFloat/Vector, the original's 4cfa30..4cfb10 order: AnimBlendNode's 2
     npch rows, and maybe CustomBuildingDNPipeline's 2 CompressTranslationFloat8 rows. Both headers are precompiled, so
     price it as gng priced Streaming.h: every unit's order, every count window and `.bss`.
  2. **handy.h's and 2DEffect.h's bodies precompiled** (anc's E and G1: handy's GETANIMHIERARCHYFROMATOMIC 955 bytes,
     2dEffect's held run 680 bytes, and #4344's ModelInfo DESTROYATOMIC copy all point that way). Measure handy.h, then
     2DEffect.h, at each position in precompiled.h, as wp1 did for sprite2d.h. handy.cpp is in NO_PCH_UNITS, so the
     ruling would have to change too.
  3. **The maths headers' place, by unit**: the 10 `epch` rows (IplStore's Min/CVector()/CVector2D, Physical's
     Rotate, carctrl's GetUp, Collision's operator/, script11's 2) and AnimBlendNode's InitSlerp (pcb D) say these units'
     original `.pch` had Maths.h/Vector.h/matrix.h precompiled but not what follows. Measure a second header holding
     only the maths headers, for those units, with pcho's ev2.py. That needs the user's approval, as #4346 did.
  4. **Timer.h later** (anc F1: AEStaticChannel_PC's two waits need GetTimeInMilliseconds past about 9.1 KB of own IL;
     Timer's UpdateVariables, pchy's t4) costs 2 to 39 own functions at every place wp1 tried. Re-measure only with
     lever 3's result in hand.
- **Brief:** "Start on fresh main. Claim on #3751 first and re-read. Land nothing in tools/ or precompiled.h without
  the maintainer's ruling. Measure lever 1 first: it's a DWARF-backed home, so if every count window holds and `.bss`
  is the same, it can land as its own PR with every gate. Then price levers 2 and 3 per unit (pcho's evall2.py/ev2.py
  under `GTASA_PCH_FILE`), then as a full build (cpo5's measure.sh with imgattr). Report each one's copies, own
  functions, image bytes, `.bss` and count rooms (carctrl, AEPedSpeech, PedGroup 5f8180, EventHandler 4c2610,
  ControllerConfig 52fe10, LoadHandlingData 5bd830) for the ruling. Re-check the 16 EMPTY_PCH_UNITS: a precompiled.h
  change doesn't reach them."
- **Estimate:** lever 1 gives 2-4 copies and about 1.5 KB. Levers 2 and 3 give 5-15 copies and 2-5 KB if ruled in.
  Lever 4 isn't known yet.

## For the maintainer (not packages)

- **streaming's RequestAnimations:** rqa's `if (0) RequestIpl(index, flags);` is FAKEMATCH (#4323's class) and worth
  -19,449 bytes, 22% of what's left. The census can't reach 0 copies without it or a new model.
- **The 30 stub copies:** the names list is wp2's ([7245242261](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7245242261)). Only tag's CTagManager::CreateTagPipeline has a DWARF
  candidate. aud137's metric question about nullsub_212's place is also open.
- **replay's 5 own functions (10 KB) and Bmx's two virtuals (2.8 KB):** no backed form in two rounds. They're blocked
  until the order model grows.
- **pathfind's SetCoors ×3:** they wait on PedGroup's and Stats' count room (pgw's plan).

## Kit

scratchpad/cpo5/, backed up to ~/.cache/gtasa-maintainer/cpo5/:
- cpo4's kit (measure.sh, seq2.py, cen.py, imgattr.py, which now takes `REF=` for the patched image);
- `mkbyobj.py` (the per-object table, with the `epch`/`npch` labels) and `byobj.txt`;
- `bycause.py`, `pk5.py` (the package totals) and `refused.py` (the SecuROM refusals by callee);
- `diffruns.py` (an object's differing runs) and `rwbytes.py` (bytes inside rewritten.csv's functions).

Docs only, so there are no gates (docs-only PRs, 2026-11-22).
