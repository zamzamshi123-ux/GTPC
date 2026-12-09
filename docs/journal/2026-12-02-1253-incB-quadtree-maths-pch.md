# 2026-12-02: QuadTree.cpp on the maths precompiled header, without its IL-only Route.h line (FAKEMATCH #4415 retired)

**Done:** QuadTree.cpp no longer reads Route.h for its IL. The line and its `FAKEMATCH (#4415)` comment go, and the unit
moves to MATHS_PCH_UNITS. That existing header holds Maths.h, Vector.h, Vector2D.h and matrix.h.

**Why it works:** the original's QuadTree.obj starts with CRect::DoesIntersect's copy (5524e0). Then come the
destructor, the two FindSectors and InSector, then CPool<CQuadTreeNode>'s copies.
- Under precompiled.h, Rect.h comes precompiled through entryexits.h and ColStore.h. So InSector waits for
  DoesIntersect, and GetAllMatching and ForAllMatching (which call InSector) go out with it: 4 out.
- Rect.h at the front of a custom precompiled.h gives the same 4, so where it sits in the `.pch` doesn't matter. Only a
  precompiled Rect.h does that.
- On the maths header the unit parses Rect.h itself, through QuadTree.h. DoesIntersect's copy then comes first and
  nothing waits.

**Measured (scratch, real cl 13, main 86f655aaa):**
- Without Route.h, precompiled.h and the short header give 4 out. The maths, empty and placeable headers give copies 0
  and own 0.
- All 37 functions keep their bytes and relocations, and `.bss` is the same.
- Route.h's line also brought a `??_H` (vector constructor iterator) copy that the image doesn't take from QuadTree.obj.
  That copy is gone now.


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
