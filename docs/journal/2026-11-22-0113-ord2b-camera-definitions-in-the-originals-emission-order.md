# 2026-11-22: #3750 (ord2b) Camera.cpp's definitions in the original's emission order

**Done:** moved function definitions (whole, with the comments right above them, nothing else changed) in Camera.cpp,
which puts 60 of its 131 out-of-place functions in place (71 left), and renamed the 14 function-static guards the move
renumbers in config/data/Game/Core/Camera.csv. No byte of the build changed and no count payment was needed: every
count-fragile function of the unit (518500, 51a740, 51b120, 51b850) kept its bytes. Every gate passed; the before and
after counts of `link7.py --compare` are in the pull request.

**Learned:** ord's order (72 out of place) flipped Process_DW_HeliChaseCam; this one, found by a narrower search
([symptom](../symptoms/2026-11-22-0113-the-order-search-takes-seconds-when-seeded-and-limited-to-a-functions-neighbours.md),
in ord2a's pull request), doesn't. So it was the particular order, which functions end up ahead of the pinned symbols,
not moving definitions as such. A guard's `?$Sn` number changes with the order and its scope part doesn't, so the
rows can be renamed by the part after the first `@`.

**Next:** hud.cpp and QuadTree.cpp (ord2c).
