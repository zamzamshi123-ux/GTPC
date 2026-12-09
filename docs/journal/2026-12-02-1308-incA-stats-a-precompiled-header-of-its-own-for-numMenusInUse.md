# 2026-12-02: Stats.cpp on a precompiled header of its own, with menusystem.h after tag.h; FAKEMATCH #4425's two include lines go (#4425)

**Done:** FAKEMATCH #4425 is retired by a `.pch` list. Stats.cpp no longer reads Physical.h and menusystem.h ahead of PlayerPed.h for their IL. Its includes are back as they were before #4431: menusystem.h after CutsceneMgr.h, no Physical.h line. It now compiles with a precompiled header of its own, `src/Game/precompiled_stats.h`: precompiled.h's 23 headers with menusystem.h right after tag.h.

**Evidence: the copy run's order.** The original's Stats.obj has three copies in a row:
- CTagManager::GetNumTags (558db0, tag.h);
- CMenuSystem::NumMenusInUse (558dc0, menusystem.h);
- CStuntJumpManager::GetNumStuntJumps (558dd0, stuntjump.h).

tag.h and stuntjump.h are precompiled. A precompiled inline's copy comes out where the unit's own IL passes the inline's offset in the `.pch` (docs/symptoms/2026-11-25-1428-*). With menusystem.h precompiled between those two headers, its copy lands between theirs.

menusystem.h doesn't reach Camera.h or handlingMgr.h, so precompiling it is allowed (rule E1): the unit keeps its `_$E` initialisers.

Without the tag's two lines, under precompiled.h, menusystem.h's place in the unit put NumMenusInUse after GetNumStuntJumps (1 copy out, rt2b/rtagB). Any slot from after tag.h to ahead of stuntjump.h gives 0 in one-unit compiles (after tag.h, shopping.h, ColStore.h, entryexits.h or Streaming.h). After stuntjump.h it gives 1. ConstructStatLine (55a780, count-fragile) keeps its bytes.

The list is a measured fit (one-unit compiles of real cl 13), not a known original list. Its name is ours.

**Gates** (`.wt/incA`, serial; main = 86f655aaa's gate run, this = the branch on 1b54afb45, which only adds #4802's 2dEffect.cpp header):

| | main | this |
|-|-|-|
| build | `matches` 23343eaae1b8ec10 | `matches`, twice (normal exe too) |
| copies out of order (seq2/cen6) | 7 in 3 objects | 7 in 3 objects |
| own functions out of place | 0 of 473 | 0 of 473 |
| adjacent original pairs (pairreg) | | fixed 0, regressed 0 |
| `.text` in place (LINK 7) | 0x42af41 | 0x42af41 |
| LINK 7 image (`--link-only --link7`) | 206 bytes differ | 206 |
| strict | 20,215 exact, 0 SUSPECT | 20,215 exact, 0 SUSPECT |
| ConstructStatLine (55a780) room (cwprobe) | Stats -2..+0 | Stats -2..+0 |

Also: try-func --all 0 failed; `--nonmatching` builds; check-relocation and data-coverage (0x0 of 0xc3) as main's; no non-`.text` symbol moved (12,875); `.bss` 0 of 1,036 objects differ (bssdump). Stats.obj: all 87 functions are byte-identical with cl's label numbers normalised, every other section is identical, and only the COMDAT order and label numbers differ. objcmp's other differing objects are #4802's (2dEffect.h's readers). cwprobe --full: all -9..+14 at 0, every room as main's. `count-windows.py --shifts -2:2 --check` passes, so `config/count-windows.csv` is unchanged. `gen-ide.py --check` passes.
