# 2026-12-02: Gangs.cpp and ClothesBuilder.cpp on the short precompiled header, without their IL-only Ped.h lines (FAKEMATCH #4331 retired)

**Done:** Gangs.cpp and ClothesBuilder.cpp no longer read Ped.h for its IL. Both lines and their `FAKEMATCH (#4331)`
comments go, and both units move to SHORT_PCH_UNITS. That existing header is precompiled.h's list without CutsceneMgr.h,
weather.h, tag.h, entryexits.h, Streaming.h and shopping.h.

**Why it works:** since gng (#4332), precompiled.h has Streaming.h after entryexits.h. That's for IplStore.obj's and
pathfind.obj's copy runs. It puts CStreaming's inlines past these two units' own IL:
- ChooseGangPedModel waits for CStreaming::HasModelLoaded, and Initialise (5de680) comes out ahead of it (the original
  has 5de5a0 first).
- GetStreamingBuffer and GetStreamingBufferSize (5a4110, 5a4120) come out after OctTree.h's copies, and PreInstanceClump
  goes out.

On the short header the unit parses Streaming.h itself: Gangs.cpp's fifth line (Android's) and ClothesBuilder.cpp's
include. Its bodies are then ahead of both.

**Measured (scratch, real cl 13, main 86f655aaa):**
- Without Ped.h under precompiled.h, Gangs has 1 own function out (Initialise). ClothesBuilder has 3 out:
  GetStreamingBuffer, GetStreamingBufferSize and PreInstanceClump.
- On the short header both are 0. The empty header, the maths header and gng's old place for Streaming.h (after
  TxdStore.h) give 0 too.
- All 13 and 53 functions keep their bytes and relocations, and `.bss` is the same.

precompiled.h's comment still says the two units "need more IL of their own (FAKEMATCH #4331)". I left it alone on
purpose: editing precompiled.h's text rebuilds every unit under its digest. This PR notes the change in build.py's list
instead.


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
