# Steam's build shows PC's text where libGTASA's rows say otherwise

Folded into docs/decompiling.md#dual-matches on 2026-11-15.

Family: order

**Symptom:** a draft written to libGTASA's line table (Android's text, which line-diff.py confirms) keeps a whole
region off in cl 13, and VC10 compiles it to code Steam's re-release doesn't have, while the two PC exes agree with each
other. `CWorldScan::ScanWorld` (72cae0): libGTASA's rows have `++count < NumHullPoints` in the edge loops' tests,
`iLowestY = Floor(lowestY)` and `i = iLowestY`, and nextRight set just before the right loop; Steam increments count at
the top of each body (`xor eax, eax` before the loop, `inc eax` at its top, stored to its slot), copies lowest into a
register for nextRight before the left loop, and compares the row counter's slot with no copy from iLowestY.
`CPedGeometryAnalyser::ComputeEntityBoundingBoxCornersUncached` (5f1fa0): Steam stores the FLT_MAX bounds before it
computes ped_base/ped_top. `CCollisionEventScanner::ScanForCollisionEvents` (604500): Steam keeps an
`if (speedSqr > 0.01f && fHitSpeed < 0.1f)` test and an out-of-line `DotProduct(right, ped forward) < 0` test whose body
leaves no code, where 1.0 has the same calls and a dead store.

**Try:** run `dual.py --nonmatching --diff` and read Steam's shape (it works on `likely` pairs too, not only
`certain` ones; check the call lists and instruction counts first). Written as Steam has it: ScanWorld VC10 68 -> 2
differing instructions, cl 13 25 -> 4 masked (count++ first in each body with `count < NumHullPoints` in the test,
`nextRight = lowest` next to `nextLeft = lowest`, the row loop counting in `i = Floor(lowestY)` itself); 5f1fa0 VC10
166 -> 148, cl 13 29 -> 23 (with Android's `ABS(OffsetWidth1) + ABS(OffsetWidth2)` too); 604500 VC10 370 -> 86, cl 13
275 -> 226 and the original's frame (0x114), with a dead `cornerAngle = 0.0f;` standing in for the body. So the PC
source can differ from the Android source revision libGTASA was built from: where line-diff is clean but cl 13 still
differs over a whole region, Steam is the better witness of PC's text.
