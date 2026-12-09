# A missing inlined `CVector` constructor record doesn't rule out the constructor; the columns do

Family: calls

**Symptom:** a function builds a local vector, libGTASA's DWARF has no `DW_TAG_inlined_subroutine` for
`CVector::CVector(float, float, float)` in it, and
[11-20-2158](2026-11-20-2158-no-inlined-cvector-float-float-float-record-in-a-function-means-its-vector-was-set-member-by-member.md)
reads that as "the vector was set member by member".

**Try:** splice the constructor form before using the missing record. r15c leaves no record for it when the
temporary is scalarised away, as in an assignment `v = CVector(a, b, 0.0f);` whose `z` nothing reads. aud10 (#3634)
spliced Android's `CRoadBlocks::GetRoadBlockNodeInfo` (roadblocks.cpp) both ways: Android's
`VecAlongRoad = CVector(..., 0.0f); VecAlongRoadBlock = CVector(...);` and the member stores give the same inlined
lists and the same 340 of 340 bytes, so the record can't tell them apart. The columns can: libGTASA's two
subtractions are at 1049:40 and 1051:40, the `-` after `VecAlongRoad.x = pLink2->GetCoorsX() ` at depth 2 (3 + 17 +
19 + 1), where `VecAlongRoad = CVector(` would put it at 46. So the member form that dmp2 landed (#3625) stands, on
the columns. A missing record is evidence only where a splice shows that the constructor form would leave one.
