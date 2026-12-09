# 2026-12-02: Frontend_PC.cpp on the empty precompiled header, Pad.h at Android's place (FAKEMATCH #4361 retired)

**Done:** Frontend_PC.cpp no longer reads Pad.h ahead of Frontend.h for its IL. Pad.h goes back to Android's place,
after fx.h, and the unit moves to EMPTY_PCH_UNITS, the existing header that holds nothing. The `FAKEMATCH (#4361)` line
goes, and this was the tag's last site: rdx's #4383 already took Radar.cpp's away.

**Why it works:** cl 13 holds an inline whose precompiled callee starts past the inline's own place in the unit's IL
(docs/symptoms/2026-11-25-1428-*).
- With Frontend.h read first under precompiled.h, GETTIMEINMILLISECONDS's body sits below
  CTimer::GetCurrentTimeInPauseMode's `.pch` offset (0xc02). So DrawContollerScreenExtraText (57d8d0) and
  CheckRedefineControlInput wait for it, and come out late.
- Under the empty header, Timer.h is parsed by the unit itself, through Frontend.h's own include of it, ahead of
  GETTIMEINMILLISECONDS. Nothing waits.
- No other header in precompiled.h includes Timer.h. So "precompiled.h without Timer.h", the maths header and the
  placeable header give the same result. The empty header is the existing list closest to "the unit parses Timer.h where
  its includes read it".

**Measured (scratch, real cl 13, main 86f655aaa):**
- Pad.h at Android's place under precompiled.h: 2 own functions out (57d8d0, CheckRedefineControlInput).
- The same under the empty header: copies 0 and own 0.
- All 54 functions keep their bytes and relocations, and `.bss` is the same.

The only other edit is a comment line in Frontend.h, which named the tag.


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
