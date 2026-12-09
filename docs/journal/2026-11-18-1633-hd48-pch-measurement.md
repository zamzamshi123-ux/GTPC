# 2026-11-18: hd48, the game built with an empty precompiled header, measured (#2746)

**Done:** `build.py --pch` (off by default; `GTASA_PCH=1` does the same for any tool that compiles through build.py):
each game file of cl 13, not RenderWare's VC6 C nor the libraries, is compiled with `/FI` and `/Yu` of an empty header
that `/Yc` makes into `build/pch/<key>.pch` once per set of flags and language (cl ignores an `/Od` the header wasn't
made with, which `keyed_object`'s compile needs, and a C file can't use C++'s header: d3d9raster.c and d3d9texdic.c).
The PCH flags are in the compile cache's key, so the two kinds of object never mix. The default build is byte for byte
what it was. Then the build, `try-func.py --all`, `rank-drafts.py`, `data-coverage.py` and `check-relocation.py` were
run both ways on c67ed16bf.

**Learned:**
- **Code.** `GTASA_PCH=1 try-func.py --all` ends in `3 failed` (18,436 lines say `matches`, the dual and equivalent
  ones as without); the 3 are all count-fragile ones whose tie-breaks follow symbol
  numbers (decompiling.md's windows), and the build is 18 bytes off, 16 of them in these:
  - 51a740 `CCam::Process_DW_HeliChaseCam`: at +430 `mov edi, [esp+0x44]` and `mov ebx, [esp+0x18]` swap (4 bytes);
  - 52fe10 `CControllerConfigManager::GetControllerSettingTextKeyBoard`: the two arguments' loads swap registers,
    `lea eax, [eax+ecx*4]` for the original's `[ecx+eax*4]` (3 bytes);
  - 5f8180 `CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTasks`: the second loop's exit reloads `pPedGroup` and
    `iNoOfPeds` in the other order (9 bytes).
  518500, 51b120, 51b850, 55a780 and 5bd830 still match, and so does everything else. On a72a2c143, after main
  moved (ControllerConfig.cpp and shared headers among it), only 51a740 and 5f8180 fail under PCH: 52fe10 matches
  there both ways, the windows moving with every count. The front end's numbering moves
  under `/Yu`: TaskCarUtils.cpp's labels come out 2 higher (`$L51934` is `$L51936`), with the same code.
- Across the 365 game objects: function bytes the same but for those three, object sizes the same to the byte,
  `.debug$S` differs in every one (the object name record's signature dword, 0 without PCH, the header's with it), 301
  have their symbols laid out another way, 65 a `.bss` section of another size (its padding, from the new order).
- **The drafts.** 6513a0 `CTaskUtilityLineUpPedWithCar::ProcessPed` compiles to the same bytes under PCH: still the one
  `mov [esp+0x28], eax` for the original's `mov [esp+0x28], 0`, rank count 1 either way. 4629e0
  `CRoadBlocks::GenerateRoadBlocks` still matches with the #3175 always-true test, and without it compiles to the same
  bytes under PCH as without, which don't match: PCH doesn't remove that FAKEMATCH. `rank-drafts.py` gives the same
  table both ways (6513a0 1, 759790 88; 759790 is VC6 and isn't compiled differently).
- **Data.** `.bss` sections found with the original's order in the asm's `.bss`: 104 to 245 (+141: 91 that differed
  and 50 that straddled), 0x2b7 to 0x3aa6f bytes defined where the original has them (0x683 to 0x3ae3b with C's
  commons), `.bss` in link order 63 of 103 to 199 of 244. `.data` and `.rdata`: no change (initialised data's order
  isn't the walk's). Of the 296 game `.bss` sections config/data/ places (#3235), only PlayerSkin.cpp's at c3f03c
  changes: `gpPlayerClump` before `m_txdSlot`, which moves RenderFrontendSkinEdit's two reads of `gpPlayerClump` from
  c3f040 to c3f03c (the build's other 2 bytes off; `try-func.py` follows the label and doesn't see it). With the two
  definitions swapped, PlayerSkin.cpp gives the original's order with and without PCH.
- **Other.** Build time: a cold build 3m59s without, 4m03s with (the compiles are a small part of it); a cached one the
  same. `build.py --nonmatching --link-only --pch` builds. `check-relocation.py` under PCH: 22 bytes differ with no
  pointer to explain them, exactly the four functions above; the rest as without.

**Decided:** nothing on main; the user decides. The measurement says an empty precompiled header costs three
count-fragile functions (and one placed `.bss` row, fixed by a swap) and gains 141 `.bss` sections, 240 KB of `.bss`
placeable from src/ in the original's order.

**Next:** if the build goes to PCH: the three functions' windows found again under the new numbering (their pads or
include positions moved, il-dump.py with the flag), PlayerSkin.cpp's definitions swapped, then the newly matching
`.bss` sections placed with data-rows.py; il-dump.py, frame-model.py, verify-cache.py and bss-order.py read
`build.compiler()` and don't take `GTASA_PCH` yet.
