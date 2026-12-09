# 2026-12-02: TaskGoTo.cpp on a precompiled header of its own with pathfind.h, without its four IL-only include lines (FAKEMATCH #4416 retired)

**Done:** TaskGoTo.cpp no longer reads AEPedSpeechAudioEntity.h, AEPedWeaponAudioEntity.h, Physical.h and pathfind.h
ahead of TaskBasic.h for their IL. The four lines and their `FAKEMATCH (#4416)` comment go. The unit gets a precompiled
header of its own, `src/Game/precompiled_taskgoto.h`: precompiled.h's headers, then pathfind.h.

**Why it works:** the original's TaskGoTo.obj has CPathNode::GetCoors(CVector &) const (667310) between
CVector2D::operator= (6672f0) and CPed::GetDesireadHeading (667380).
- A precompiled inline's copy comes out when the unit's own IL passes its `.pch` offset
  (docs/symptoms/2026-11-25-1428-*).
- On precompiled.h without the four lines, operator= is at `.pch` 40,881 and GetDesireadHeading at unit offset 72,729.
  GetCoors is read by the unit after TaskBasic.h's Ped.h (unit 148,999), so it comes out late.
- With pathfind.h after precompiled.h's list, GetCoors's offset lands between the two (about 52.5K).
- pathfind.h includes only dma.h and Vector.h. It doesn't reach Camera.h or handlingMgr.h, so the object keeps its `_$E`
  initialisers (rule E1).

**Measured (scratch, real cl 13, main 86f655aaa):**
- Without the four lines, precompiled.h and the empty, maths and placeable headers each leave 1 out (GetCoors), and
  TaskGoTo.obj's `.rdata` order changes. The short header leaves 6 out.
- With the new header: copies 0 and own 0. All 559 functions keep their bytes and relocations, and `.rdata` and `.bss`
  are the same.


**Gates.** I ran the full set once on all five of incB's `.pch` PRs together (#4361, #4331, #4415, #4416, #4405), on
main 86f655aaa, as run `c1` against base run `b0`. Each change touches only its own units' lists and text, so their
objects are the same alone as together. This branch was then built alone too (below).
- build.py: `matches` twice, sha 23343eaae1b8ec10, and the normal exe matches.
- try-func --all: 0 failed. --nonmatching builds.
- check-relocation: main's 7 address-like values. data-coverage: 0x0 of 0xc3.
- LINK 7:
  - copies out of order 7 in 3 objects, both before and after; own 0 of 473.
  - pairreg: fixed 0, regressed 0. newsyms: none moved.
  - objects at the original's address: 880 of 883, as main.
  - `.text`, `.rdata` and `.data` in place as main.
- The real `--link-only --link7` image: 206 bytes differ, as main (rebuilt and matching after).
- strict: 20,215 byte-exact, 0 SUSPECT, as main.
- objcmp: only the changed units' objects differ, by `.text` order and cl's label numbers. fncmp compared every
  function's bytes and relocations with the labels normalised: no differences. QuadTree.obj also loses Route.h's
  unselected `??_H` copy. Other objects differ only in timestamps and debug bytes.
- bssdump: 0 of 1,036 objects differ.
- cwprobe --full: all -9..+14, as main. Every joint room is as main's, except ControllerConfig's, which goes from -7..+1
  to -6..+12.
- count-windows --shifts -2:2 --check passes. 52fe10 reads -2..+2, wider than the csv's -2..+1, so the csv is unchanged.
- gen-ide --check: 0.
