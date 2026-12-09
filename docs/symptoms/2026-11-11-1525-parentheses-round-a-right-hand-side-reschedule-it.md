# Parentheses round an assignment's right-hand side, or round a term, reschedule it

Folded into docs/decompiling.md#floats on 2026-11-15.

Family: floats

**Symptom:** the same instructions as the original, but a commutative x87 load order (`fld [ecx + 4]; fadd [ecx + 0xc]`
for `fld [ecx + 0xc]; fadd [ecx + 4]`), an integer `movsx`/`mov` placed one instruction off around an `fmul` by a
`__real` constant, or a spilled copy of one operand where the original spills another, and no operand or statement order
in the source moves it. Seen in Collision.cpp (#17): `TestSphereBox` (4120c0, the y test's radius first),
`CalculateColPointInsideBox` (411ec0, the position copied before fDepthZ's store), `RayPolyPOP` (415620, a dot product's
z term), the vertices' decompression in `ProcessVerticalLineTriangle` (4147e0), `TestLineTriangle` (413ac0) and
`ProcessLineTriangle` (4140f0), and `TestLineSphere` (417470).

**Try:** parentheses that change nothing in C++, one site at a time: round each sum of a comparison
(`(x + r) < min.x`), round each arm of a `?:` (`c ? (a - b) : (b - c)`), round an initialiser
(`float t = (DotProduct(d, n));`), and inside a header inline (`v.x = (cv.x / 128.0f);` in
`DecompressTranslationVector`, which matched 4147e0 and helped `CGlass::CarWindscreenShatters`). They act like the
symptom files on counts (2026-11-11-0000, 2026-11-10-0603): a parenthesised expression shifts cl's numbering, so one
added in one place can flip an order further down the function (in `ProcessColModels` parentheses round
`0.35f * m_fRadius` fixed the inlined `TestSphereBox` copies earlier in the function, and others in the disk loops
flipped them back). A greedy search that wraps each single-line assignment in turn and keeps what lowers the byte count
is cheap (about 3 s a try) and found `TestLineSphere`'s last 11 bytes. Parentheses round a whole single call are a
FAKEMATCH (#1692); round a sum, a difference or a quotient they read as ordinary style.

**More (#6, #174):** a difference in an initialiser fixed a dot product's term order further down
(`float fCompression = (1.0f - fCompressionRatio);`, `CPhysical::ApplySpringCollisionAlt` 543d60); round the z difference
in three tests (`(end.z - start.z) > 0.0f`) put other work between each `fcomp` and its `fnstsw` as the original does
(`CWorld::ProcessVerticalLineSectorList_FillGlobeColPoints` 5636a0); and round each coordinate in a header inline's
constructor call (`CVector((CoorsX / 8.0f), (CoorsY / 8.0f), (CoorsZ / 8.0f))` in `CPathNode::GetCoors()`) moved the
copy of its result into a by-value argument (`CWorld::RemoveFallenPeds`/`RemoveFallenCars`). Round a lone `DotProduct`
it fixed a store's place (`ApplySpringDampening`, FAKEMATCH #1713) and a dead x87 copy (`ProcessLineOfSightSectorList`,
#1719). The greedy search only tries single-line statements: tests, call arguments and header inlines need trying by hand.

**More (#161):** round a product with a folded angle constant, with a call between it and its use
(`float ViewWindow = (CDraw::GetFOV() * (PI / 360.0f));` then `CDraw::CalculateAspectRatio();`), they moved the next
global's load (`CDraw::ms_fAspectRatio`) and its push to after the `fptan`, as the original has them
(`DoRWStuffStartOfFrame_Horizon` 53d7a0). Android writes the conversion as `* (PI / 360.0f)`, not with DEGTORAD:
`DEGTORAD(fov * 0.5f)` and `DEGTORAD(fov) / 2` gave the same single `fmul` but didn't move the load.
