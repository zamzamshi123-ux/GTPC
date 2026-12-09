# 2026-12-02: ControllerConfig.cpp on a precompiled header of its own with AnimBlendAssociation.h, without its invented count payment (FAKEMATCH #4405 retired)

**Done:** ControllerConfig.cpp's invented count payment (`enum eControllerConfigCountPayment`, 44 symbols) goes. The
unit gets a precompiled header of its own, `src/Game/precompiled_controllerconfig.h`: precompiled.h's headers, then
AnimBlendAssociation.h.

**Why it works:**
- GetControllerSettingTextKeyBoard (52fe10) keeps its bytes only while its key symbols' numbers sit in a narrow window
  mod 64.
- #4405's own text gives the cause: Ped.h stopped including AnimBlendAssociation.h, as Android's and libGTASA's DWARF
  Ped.h don't. That took 299 symbols from ahead of the keys.
- Precompiled, the header gives the unit those symbols back without a line in its text. The unit doesn't read
  AnimBlendAssociation.h itself, and it doesn't reach Camera.h or handlingMgr.h.

**Measured (count-windows --shifts -32:31 --only Core/ControllerConfig.cpp, main 86f655aaa):**
- main (with the enum): `#########....##....###...#########.#########..#.#.#.#.#.#.#.####`, room -7..+1.
- Without the enum on precompiled.h, 52fe10 still matches at 0. But that's shift -44 = +20 on main's map, a lone `#`
  between two `.`s: no room at all.
- Without the enum, on the new header: `##########....##....###...###################..#.#.#.##..#.#.###`, matches, room
  -6..+12. The window gets wider, and count-windows --check passes.
- Scratch: all 63 functions keep their bytes and relocations, and `.bss` is the same.

The file's head comment now gives the new room.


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
