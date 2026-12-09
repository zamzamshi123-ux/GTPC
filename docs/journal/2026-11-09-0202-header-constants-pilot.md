# 2026-11-09: the shared header constants' initialisers, a pilot

**Done:** #383's repeated block, the dynamic initialisers of `const float`s defined from other `const float`s, is
written as headers: `MIN_HORIZONTAL_ACCEL` in Camera.h after `MAX_HORIZ_MOUSE_ACCEL`, and in handlingMgr.h
`GAME_ACCELERATION_CONST`, `G_fGravity`, `GAME_VELOCITY_CONST` (Android's names) with `HEADER_CONST_50`,
`HEADER_CONST_3_6`, `HEADER_CONST_1_50` and `HEADER_CONST_100_3_6` as placeholders. Frontend.cpp's `extern float
MIN_HORIZONTAL_ACCEL` and the #608 copies in handlingMgr.cpp, Bike.cpp and Automobile.cpp's drafts went, and their alias
rows carried over (`__local_<unit>__<name>`, as `cl` gives these statics C names). 154 initialisers of 29 files were then
accepted by key. `build.py` matched throughout, 4c27d4 included.

**Learned:** function-local statics' guard words are numbered with the initialisers, so 24 units' `$S<n>` alias rows had
to move (docs/symptoms/2026-11-09-0202-guard-words-renumber-with-initialisers.md). The block is two headers, and which
file a block is in has to come from the `.bss` it writes
(docs/symptoms/2026-11-09-0202-header-constants-two-headers.md).

**Next:** the other ~255 blocks, a batch of units at a time: find the unit by its `.bss`, make sure it includes Camera.h
(and handlingMgr.h if the block has the five), fix its `$S` rows if an include was added, then `try-func --accept` each
address with `_$E[_MIN_HORIZONTAL_ACCEL]`, `_$E[_HEADER_CONST_1_50]`, `_$E[_HEADER_CONST_100_3_6]`,
`_$E[_GAME_ACCELERATION_CONST]`, `_$E[_G_fGravity]`, `_$E[_GAME_VELOCITY_CONST]` in 0x20 steps. Files not in `src/` yet
wait for their chunk.
