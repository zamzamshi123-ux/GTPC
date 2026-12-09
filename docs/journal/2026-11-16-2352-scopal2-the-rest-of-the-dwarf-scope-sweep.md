# 2026-11-16: scopal2: the rest of the DWARF scope sweep

**Done:** the ~50 matched functions of `nearmiss/fscope-scanall.txt` that scopal (#2958) left, Camera.cpp's included. Each
local whose scope contradicted libGTASA's DWARF was moved to the DWARF's scope where the bytes stay exact; all functions
still match (try-func over each file and `--all`: 0 failed; Camera.cpp and `--all` after each Camera change).

- Aligned, no tag (43): early returns or an `else` round the rest after a return (the 2239 symptom's method) in 4bbb90,
  591f90, 4dc6d0, 50a4f0, 6cf030, and in 460850, 460a50, 460ee0, 4aaf70, 595590, 59e480, 5dc290, 5e4390, 5105c0, 635200,
  64e3b0, 657380, 658200, 676640, 693610, 6f7900, 718a10; a declaration moved to function level in 499690, 4e5cd0, 4e6380,
  526fc0, 538f40, 5f3c20, 64b080, 68bbd0, 712810, 7326d0, 732f30; into a block in 59e750, 61d0b0, 61d400, 7002d0; and a
  block of its own that no test row opens (its rows two tabs in, or none before it) in 41a5a0, 50eb70, 571d90, 6bdea0,
  6cffd0, 737c80.
- Tagged FAKEMATCH (#2933), 2: 6883d0 (vec2DStickVector's block is libGTASA's attach-test else arm, but PC computes the
  magnitude before the test) and 72a820 (vel's block is the arm of a mobile-settings test PC lacks). Both use bare braces
  for the DWARF's scope.
- Not moved, 5: 533790, 4a2c40, 621e00, 687f30 (constants clang listed at function level on lines inside a block) and
  70a960 (already tagged #2834 for this scope). 51c760's "local" was a static: unk_8ccdb8 is now theCameraRoughDistToGround.
- Static locals' decorated names moved with the new scopes in five functions; their alias rows are renamed (symptom
  2026-11-16-2352).

**Learned:** a block with no test row in front of it (the rows inside two tabs in) is common in libGTASA (Trailer's and
Bike's ProcessEntityCollision, AddProjectile, SphereVsEntity, GetForMap, Process_1rstPersonPedOnPC), and a bare block gives
the same bytes.

**Next:** the fscope "mates differ" lines (declaration order within a scope) weren't part of this sweep.
