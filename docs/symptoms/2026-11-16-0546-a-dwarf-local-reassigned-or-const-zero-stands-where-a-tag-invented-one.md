# A DWARF local reassigned, or const 0, stands where a tag invented one

Family: locals

**Symptom:** a matched function keeps a second local (`vert2`, `fFrontAngle`) or a `bool bDebug = false;` flag that
the DWARF doesn't list, tagged as invented, while the DWARF lists one local of that role in the block, or an unused
const-0 local Android declares and our text dropped.

**Try:** read the DWARF local's location list and the block's rows, and reuse it. In `CTaskSimpleGangDriveBy::AimGun`
(628350, #2397) `fSideAngle`'s list holds both angle differences (from 4e5b94 and 4e5bd0) and the cosine (D10, the
multiply's s20 at 8686), and the rows put each step on a line of its own (8679 the difference, Sin inlined at 8680, 8682
the lean product, 8684, Cos at 8685, 8686): `float fSideAngle = desiredYaw - ...; fSideAngle = CMaths::Sin(fSideAngle);
desiredPitch += fSideAngle * lean;` and the same for the cosine, which matches where fFrontAngle stood. In
`CSkidmarks::Render` (720640, #2732) the DWARF's one `vert` (506) moves on to the second vertex: its setters' rows
(515, 516-518, 519, 520) are laid out as the first vertex's (507, 508-510, 511, 512), which Android's indexed
arguments don't fit, and 513-514 leave a row-less line for `vert = &TempVertexBuffer.m_3d[Point * 2 + 1];` (the dead
block stays: without it the loop unrolls). In `CCollisionEventScanner::ScanForCollisionEvents` (604500, #2755)
Android's `uint16 nForceStep = 0;` (DWARF 3338, const 0, at the line our `bDebug` stood on) takes the flag's place and
the bytes don't change; a block mobile compiled out takes its assignments' locations with it, so const 0 doesn't rule
out one there. The same function's door arm: libGTASA's only row in the block is the time's store at 3667, the second
of the two lines between the braces, so the row-less `vol = 40.0f;` is 3666, first, where Android has it second.
