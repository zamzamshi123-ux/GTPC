# 2026-11-12: il1, symbol numbers from cl's own files, and what the mod 64 is

Task: see inside cl 13 instead of sweeping 0-64 declarations: keep the front end's intermediate files, read symbol numbers
out of them, and log register allocation.

**Done**
- Kept the IL: `/Bd` shows `c1xx.dll -il <TEMP>\_CL_<id>` and C2 reading the same prefix. CL.EXE deletes the files with
  `_unlink`; a copy with that import renamed `_getpid` leaves `_CL_<id>ex`, `gl`, `in` and `sy` (C1XX.DLL and C2.DLL
  untouched). The same works for VC6, whose prefix has no `_CL_`.
- Decoded symbol records well enough for names and numbers (the symptom note has the layout) and wrote
  `tools/il-dump.py`: all symbols, `--grep`, or `--function` for what one function's listing refers to and its frame.
- Validated: `gHandShaker` = 93630 (62) and the 21-63 window, re-measured with try-func at 0, 1, 2, 22, 23, 24 pads;
  `"CompPotPedCollResp"` = 53587 (19) and its 0-54 window, re-measured at 0, 35, 36.
- Found the table behind mod 64 (C2's constant temporaries, `1086fc4c`), proved it by rotating its hash in a scratch copy,
  and added two hooks to `tools/patch-c2.py` that log its release order (`C2LOG: constants` / `constant`). The logging
  DLL's objects were the same as stock cl's, but for the timestamps, for Camera, EventHandler, Stats, train, PedGroup,
  AEPoliceScannerAudioEntity, Ped and Automobile. `logging-cl.py` now remakes its copy when patch-c2.py is newer.
- `try-func.py --frame` lost every slot listed before a `tv<n>` or `$T<n>` line (4 of 36 for Process_DW_CamManCam), as
  `build.FRAME_SLOT` didn't take them; it does now.

**Learned**
- The listing's `$<n>` suffixes are the IL numbers; `$T<n>` are front end temporaries, `tv<n>` C2's own.
- In Process_DW_CamManCam the unused temporaries are the constants 7, 15, 21 and gHandShaker; it must go after the 21. In
  ComputePotentialPedCollideResponse the literal must go before the constant 1207 (bucket 55), and crossing eight other
  unused constants doesn't matter.
- Register numbers, the register-symbol field and a round-robin scratch register picker are in the symptom note. The
  graph-colouring allocator (P2\color.c) wasn't found in the time: its hot code has no asserts to name it.

**Next**
- Find color.c's assignment loop (the callers of the register-order table at `1086c2c4` are a start) and log candidates
  with their weights.
- VC6's C2.DLL not looked at.
