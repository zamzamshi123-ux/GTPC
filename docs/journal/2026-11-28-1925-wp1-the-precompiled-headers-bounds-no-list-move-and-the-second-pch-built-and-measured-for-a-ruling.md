# 2026-11-28: #3751 (wp1) the precompiled header's bounds: no list move, and the second `.pch` built and measured for a ruling

**Asked (maintainer, 2026-11-28):** cpo4's WP1 (#3751 comment 7243494047): price sprite2d.h earlier in precompiled.h
(Sprite's AddTrilistIndices, 5,270 bytes from one copy), then Rect.h earlier, then measure, without landing, pchx's
second precompiled header without the maths headers for 17 units. Bring back exact numbers for the ruling: copies, own
functions, image bytes, the count rooms (carctrl's and AEPedSpeech's too) and `.bss`.

**Answer:**
- **No list move helps on today's main**, so precompiled.h is unchanged:
  - sprite2d.h has no place in the list that puts AddTrilistIndices at the original's place;
  - Rect.h earlier is neutral at best (+0 to +2 copies), since #4338 freed loadingscreen.cpp by itself;
  - Timer.h later (zsrv's wp3 lead) costs 2 to 39 own functions at every place.
- **The second `.pch`** (an empty header, `/Yu` of it, for pchx's 17 units) was built as a real build.py mechanism in a
  private copy of the tree. Against main 5e7022f14 it gives:
  - copies **322 → 298**, own functions **10 → 9** (font's PrintChar);
  - LINK 7 image **123,044 → 98,852** bytes differ (patched **121,036 → 95,949**);
  - `.bss` the same in all 473 objects, and every gate passes.
  
  It needs the maintainer's ruling, so nothing of it is in this PR. This entry changes only docs/.

## Method

- **Per unit** (pcho's `evall2.py`/`cmpev.py`): all 360 game units are compiled under a header given by
  `GTASA_PCH_FILE`. For each, the kit counts own functions out, copies out against seq2's original addresses, the `.bss`
  order and the bytes of every own function. Main's own list, given as a file, reproduces main exactly (0 changes).
- **Whole game** (cpo4's `measure.sh`): a full `build.py`, then seq2, `link7.py --compare`,
  `build.py --link-only --link7`, `imgattr.py` and bssdump.py. `count-windows.py --shifts -32:31` measured the count
  rooms, and gates.sh ran every PR gate.
- The second `.pch` ran in a copy of the worktree (scratch only). One trap: a copied build/pch keeps the first tree's
  absolute paths in the `.pch`, and the units then see two copies of LinkList.h. Delete build/pch in a copy.

## sprite2d.h (lever 2)

sprite2d.h was tried right after each of the list's 23 headers (on 5770cbfca; s00-s14 per unit, then stopped):
- AddTrilistIndices stays out of order at every place, even first in the list.
- From the top down to after matrix.h it costs 100 to 137 own functions, because it brings Rect.h, Vector2D.h and
  color.h with it.
- After AnimManager.h and later it freed only loadingscreen's two, which #4338 freed since.

Under an empty `.pch` (sprite2d.h parsed in the unit at Sprite.cpp:3), AddTrilistIndices comes out at the original's
place. But CCamera::GetViewMatrix and CalcHorizonCoors then go out of order. So the original's Sprite.cpp parsed
sprite2d.h's body itself, ahead of Camera.h's, and our precompiled copy can't have that from any place in the list.
It's a unit-side or second-`.pch` question (Sprite isn't one of the 17), not a list order.

## Rect.h (lever 3)

Rect.h was tried right after each header ahead of entryexits.h, where it comes in today (r00-r16, per unit):

| Rect.h right after | own (main 11) | copies (main 324) | on 5770cbfca |
|-|-|-|-|
| (top) to Draw.h | 40-79 | 329-341 | |
| matrix.h to Quaternion.h | 11 | 325-332 | |
| TxdStore.h | 11 | 324 | |
| AnimManager.h to PC_PlantsMgr.h | **9** (loadingscreen's two) | 325-326 | entryexits -1, CustomCarEnvMapPipeline +2 (its own IsTextureUsingEnvMap2FX and IsCustomEnvMapPipeMaterialDataDefault), weather +1 |
| CustomCarEnvMapPipeline.h | 11 | 324 | no change |

The full build of Rect.h after PC_PlantsMgr.h on 5770cbfca gave copies 324 → 325, own 13 → 11 and an image 581 bytes
better. Moving CustomCarEnvMapPipeline.h ahead of Rect.h with it (c09-c14) kept loadingscreen's gain at 0 copies' cost.

On 5e7022f14 (after #4338, which put loadingscreen's two in place through NewChunkLoaded's order) they come to nothing:

| on 5e7022f14, per unit | own (main 8) | copies (main 322) |
|-|-|-|
| Rect.h after AnimManager.h | 8 | 324 |
| Rect.h after PC_PlantsMgr.h | 8 | 323 |
| CustomCarEnvMapPipeline.h then Rect.h, after weather.h | 8 | 322 |

So Rect.h earlier has nothing left to buy. QuadTree's copies (CRect::DoesIntersect among them) don't move at any place.

## Timer.h later (zsrv's wp3 lead)

Timer.h was tried right after each of the next 10 headers, on 5e7022f14 (per unit; t01-t10, then stopped):

| Timer.h right after | own (main 8) | copies (main 322) |
|-|-|-|
| Clock.h, FileMgr.h | 10 (TaskCollisionResponse, TaskPartner) | 322 |
| Draw.h | 14 | 323 |
| matrix.h to TxdStore.h | 44 | 322-323 |
| AnimManager.h, Renderer.h, CutsceneMgr.h | 46-47 | **317** |

After AnimManager.h the copies the lead names do come in: AnimManager 14 → 9, carai 5 → 3, script12 5 → 3, cheat 3 → 2,
script 32 → 30, and Collision, script5, record and AEStaticChannel_PC each go 1 lower. But 39 own functions the original
has in place are held: TaskBasic 8, TaskCar 6, TaskFlee 5, TaskGoTo 5, two each in Clock, Frontend_PC, Radar, lights and
taskallocator, and more. pcho measured Timer.h after Streaming.h and last at 54 and 63. So the original's Timer.h was
early, as ours is. Those units' copies are the units' own IL, not the list.

## The second `.pch`, for the maintainer's ruling

**Mechanism (scratch, not landed):** a list SECOND_PCH_UNITS in build.py. Its units get `/FI` and `/Yu` of a second
header, made once by `/Yc` of PCH_UNIT (as the C header is), instead of precompiled.h's. Each object's cache key carries
the header's digest. That's about 30 lines in pch_flags, compile_key and a second_pch_flags. The ide/ projects
(gen-ide.py) would need the same per-file setting. It's the patch `apply2.py` in the kit.

**Units (pchx's 17):** WeaponInfo, fluff, Physical, IplStore, AnimBlendUpdate, carctrl, Collision, TaskBasic, font,
ColModel, script4, script5, script11, FileLoader, FileLoader_overlay, Frontend, AEPedSpeechAudioEntity.

| | copies (seq2) | own | `.text` in place | objects at the original's address | LINK 7 image, bytes differ (patched) | `.bss` | build |
|-|-|-|-|-|-|-|-|
| main 5e7022f14 | 322 | 10 | 0x41109f (97.57%) | 800 | 123,044 (121,036) | 240/240 | matches |
| A: empty second `.pch` | **298** | **9** | 0x4163ff (98.06%) | 809 | **98,852 (95,949)** | 240/240, 0 of 473 objects differ | matches |
| A on 5770cbfca (before #4337/#4338) | 324 → 300 | 13 → 12 | 97.22% → 97.70% | 798 → 807 | 137,827 → 113,665 (135,819 → 110,762) | 0 differ | matches |
| B: `<stdio.h>`, `<stdlib.h>`, `<string.h>` second `.pch` (5770cbfca) | 300 | 12 | 97.70% | 807 | 113,665 (110,762) | 0 differ | matches |

A and B are the same in every number (pchy found that B keeps main's `__real@` `.rdata` order in four objects, where A
reorders it. `.rdata` in place is 0x47af3 in all of them).

**Where A's 24,192 image bytes come from** (imgattr.py, main → A):

| object | bytes |
|-|-|
| Physical | -10,591 |
| font | -4,355 |
| outside every object's `.text` | -1,807 |
| fluff | -1,720 |
| IplStore | -1,707 |
| TaskBasic | -1,398 |
| FileLoader_overlay | -601 |
| WeaponInfo | -586 |
| ColModel | -312 |
| AnimBlendUpdate | -251 |
| AEPedSpeechAudioEntity | -199 |

The others are under 110 each, and the worst is Camera at +10.

**Count rooms** (`count-windows.py --shifts -32:31`):

| function | main | A |
|-|-|-|
| carctrl 42f3c0 | -32..+31 | -32..+31 |
| carctrl 430050 | -32..+5 | **-32..+3** |
| AEPedSpeech 4e4840 | -17..+31 | **-32..+29** |

All three match at 0. Only these two units of the 17 have count-fragile functions. Every other unit compiles the same
objects, so no other room moves.

**Gates on A** (main 5e7022f14, the copy):
- build.py `matches`, and the original's sha256 starts 23343eaae1b8ec10;
- the patched exe equals config/gta_sa_patched.sha256;
- `try-func.py --all`: 0 failed;
- `--nonmatching --link-only` built;
- check-relocation: only the usual _TEXT_HA and .rsrc values;
- `link7.py --nonmatching --check`, `gen-ide.py --check` and check-build-tools all exit 0.

**What it needs ruled:** this is a build mechanism that gives 17 units another precompiled header. That's close to
per-file settings, which the rules keep out (the NO_PCH_UNITS exception aside). The evidence for it is only the
function order: pchx found no folder, no subsystem and no Android include pattern that picks these 17. In a VS.NET 2002
project it would be a per-file "Use Precompiled Header" setting. That fits the object order, which interleaves the 17
with the other units.

## Next

- If the second `.pch` is ruled in: land the mechanism, ide/ with it, and a comment per unit with its evidence, as for
  NO_PCH_UNITS.
- Sprite's AddTrilistIndices wants sprite2d.h parsed by the unit, but Sprite.cpp doesn't qualify for the second `.pch`
  either: under it CalcHorizonCoors (an own function) and GetViewMatrix go out instead. What the original's Sprite.cpp
  had ahead of Camera.h is still open.
- Timer.h's copies (AnimManager, carai, script12, cheat) are the units' own IL. Nothing in the list frees them without
  holding the Task units.
- Kit: scratchpad/wp1/, backed up to ~/.cache/gtasa-maintainer/wp1/. It has `apply2.py` (the second-`.pch` patch),
  `units17.txt`, `measure2.sh`/`gates2.sh` (for the copy), `ev/` (pcho's per-unit kit, with the sweep's headers in
  `ev/pch/`, and `sweep1-3.txt`), and the measure, count-window and imgattr outputs.
