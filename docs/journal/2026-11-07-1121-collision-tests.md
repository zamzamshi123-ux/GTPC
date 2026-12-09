# 2026-11-07: Collision.cpp's geometric tests (#17, part)

**Done:** took 42 of the chunk's 75 functions, the self-contained tests and the triangle plane cache, and left the drivers
(ProcessColModels, ProcessLineOfSight, ProcessVerticalLine, the camera's sphere casts) free. 33 match, 8 are drafts and
one (4160f0, the `CLinkList` constructor) stays in asm, as only the static `ms_colModelCache`'s initialiser uses it and a
global with a constructor can't be defined yet. Two asm labels were wrong: 412c70 is `TestLineBox_DW` (`TestLineBox` is
413070, a jump to it) and 4114d0 (`freeCollisionFilePool`) is `CColStore::Shutdown`; both are renamed across `asm/`.

**Learned:** see the two symptom files of this time. Also that `if (a * b > 0.0f) return false; else {...}` gives
`test ah, 41h; je` where these functions have `jp`, which is `if (a * b <= 0.0f) {...} return false;` (the existing table
row), and the same for `t < ratio` around the colpoint's stores. The `CLinkList<CCollisionData *>` copies that Init,
Shutdown and CalculateTrianglePlanes use are emitted as soon as those are written as Android has them.

**Decided:** ProcessDiscCollision keeps two locals for the wheel offset's differences, as a FAKEMATCH (#957). The line
triangle tests (TestLineTriangle, ProcessLineTriangle, ProcessVerticalLineTriangle) are drafts that differ only in how the
switch's cases are scheduled; TestSphereTriangle, ProcessSphereTriangle, TestLineSphere, TestSphereBox and
CalculateColPointInsideBox are drafts with what differs in their comments.

**Next:** the switch scheduling of the line triangle tests is one problem for three functions; ProcessSphereTriangle's
frame is 12 bytes bigger than the original's.
