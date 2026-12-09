# A line's column gaps give its operand order, and the brackets its slack holds

Family: floats

**Symptom:** a matched function needs a bracket or an operand order that changes nothing in C++ (a #1766-style tag), and
libGTASA's row columns for that line are neither Android's text's nor ours: the gaps between them differ by a few
characters, or a row sits at a column where Android's operand isn't. `line-diff.py` shows it as a `col` hunk, often
marked `=` (Android's text has it too), and it's easy to read as spacing.

**Try:** fix the line's start from a neighbouring row of fixed shape (a call's name, an `if (` at depth + 5), then
compile candidate texts of that line with r15c in Android's file (`line-diff.py --text` on Android's function with the
line changed, `--json` for the rows) and keep the one whose gaps and offsets are the original's. Where the original has spare characters the
file's own spacing can't explain, try each bracket placement that uses exactly them in cl 13, as VC6's RW spacing was
(11-15-1338). Six lines settled this way (fm2):

- `CRoadBlocks::CreateRoadBlockBetween2Points` (4619c0), the barrier's RandomRot (942: `*` at 23, `-` at 65): the
  constant first, and 42 characters from the `*` to the `-`, 3 more than the plain text; of the placements that use 3,
  `0.003f * ((((CGeneral::GetRandomNumber()) & 255) - 128.0f))` alone matches, without the whole-RHS bracket #2751 had.
  (The `+= (CGeneral::GetRandomNumber() & 15) * 0.05f` lines of the same function have Android's spacing exactly.)
- `CLoadingScreen::GetClockTime` (590280): the call at 16 is one character after `\tfloat time = `, so the bracket
  #1766 had is the original's; 1069's subtraction 2 before its load is `time = time - m_PauseTime`, not `-=`.
- `CPhysical::ApplySpringCollisionAlt` (543d60) and `ApplySpringCollision` (543c90): the subtraction at 29 is one after
  `\tfloat fCompression = 1.0f `, in both: `(1.0f - fCompressionRatio)`.
- `CShadows::CastShadowEntityXY` (7086b0): the plane z line has `pToList[C].x * normal.x` (the load before the `*`),
  Android's operands the other way round; and every one of its 36 lerp lines brackets both products, `(a * Interp) +
  (b[PointsOnFromList-1].x * (1.0f - Interp))` (the only one of 16 combinations of the two brackets and two spacings
  whose gaps fit 2910-2913). With all 72 cl 13 is 74 bytes off, so the count brackets stay.
- `CBrightLights::Render` (7241c0): `Size * CMaths::Sin(...)` and `Size * CMaths::Cos(...)` (2035: the multiply at 23,
  Vertex's conversion at 37, at the loop body's 7 tabs), Size first where Android has it last.

It cuts the other way as often: Points[0]'s and the Distance lines' brackets in 7086b0, ForwardTX's, the inner bracket
of `CVehicle::ProcessBoatControl`'s TurnResistance line (6dbce0: `1/(1+1000*m_vecTurnSpeed.x*...)`, no room for a
`(`), `CPathFind::GeneratePedCreationCoors`'s `(TestDist * TestDist)` (44e790) and FightHitCar's mass bracket (61d0b0)
have no room in the columns.
