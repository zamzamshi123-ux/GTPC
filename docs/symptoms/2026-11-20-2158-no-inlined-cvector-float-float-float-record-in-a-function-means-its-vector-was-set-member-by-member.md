# No inlined `CVector(float, float, float)` record in a function means its vector was set member by member

Superseded by docs/symptoms/2026-11-21-0112-a-missing-inlined-cvector-constructor-record-doesnt-rule-out-the-constructor-the-columns-do.md: r15c leaves no constructor record for Android's constructor text either (aud10, #3634); GetRoadBlockNodeInfo's member stores are backed by the columns, not by the missing record.

Family: calls

**Symptom:** ours builds a local vector with the constructor, `CVector v(a, b, 0.0f);`, and libGTASA's DWARF declares
that local at function scope, on a line well before the code that fills it. cl gives the same bytes either way.

**Try:** look for the constructor's `DW_TAG_inlined_subroutine` in libGTASA's function. libGTASA records the inlined
`CVector::CVector(float, float, float)` 1,659 times elsewhere, so a function with none didn't call it: declare the
vector where the DWARF says and store its members. `CRoadBlocks::GetRoadBlockNodeInfo` (roadblocks.cpp, dmp2 #3625) has
`VecAlongRoad` on 1033 at function scope and no constructor record; an r15c splice of this into Android's file gives
libGTASA's code and DWARF exactly, where the constructor form doesn't:

```cpp
bool CRoadBlocks::GetRoadBlockNodeInfo(CNodeAddress Node, float &Width, CVector &VecAlongRoadBlock)
{
    CVector VecAlongRoad;
    CPathNode *pNode = ThePaths.FindNodePointer(Node);
    ...
        VecAlongRoad.x = pLink2->GetCoorsX() - pLink1->GetCoorsX();
        VecAlongRoad.y = pLink2->GetCoorsY() - pLink1->GetCoorsY();
        VecAlongRoadBlock.x = VecAlongRoad.y;
        VecAlongRoadBlock.y = -VecAlongRoad.x;
```

The `z` store went with the constructor: nothing reads `VecAlongRoad.z`. Same bytes under cl.
