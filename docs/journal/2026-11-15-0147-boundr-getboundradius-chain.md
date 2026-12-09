# 2026-11-15: CEntity::GetBoundRadius through CModelInfo::GetBoundingBox(i) (boundr)

**Done:** #2548's audit named CEntity::GetBoundRadius as the next shared header difference. libGTASA's DWARF has it
after CEntity's class (Entity.h def 512, its one row at 520:36) and inlines, at every caller, CModelInfo::GetBoundingBox(int)
-> GetModelInfo + CBaseModelInfo::GetBoundingBox, then CBoundingBox::GetBoundRadius. Column 36 is `m_nModelIndex` in a
tab-indented `return CModelInfo::GetBoundingBox(m_nModelIndex).GetBoundRadius();`, which is Android's Entity.h text.
21 of our units defined it as `CModelInfo::GetModelInfo(m_nModelIndex)->GetColModel().GetBoundRadius()` (occlusion.cpp
through CModelInfo::GetColModel(int)); only streaming.cpp had the original's chain. All 21 now have it, each still
defining it where it's used, since putting it in Entity.h would cost symbols in every unit that reads Entity.h.
- 18 of the units had no CBaseModelInfo::GetBoundingBox body, so it's defined right before GetBoundRadius there, as in
  streaming.cpp. Physical.cpp's definition moved up from ahead of ProcessCollisionSectorList to before GetBoundRadius,
  so GetBoundRect and ProcessShiftSectorList, which come before the old place, can inline it. Camera.cpp and
  Entity.cpp already had it, so only the body changed there.
- The full build matches, try-func --all fails 0 (nothing flipped, Camera.cpp's 518500/51a740/51b120 included) and
  rank-drafts gives the same counts for all 16 drafts in these units before and after. After merging main (#2544),
  GenerateOneRandomCar (430050), which calls GetBoundRadius, still matches.

**#454 retried under the chain:** 5f3880 LiesInsideBoundingBox and 5f3970 IsEntityBlockingTarget are still 4 bytes
off each (2 instructions: the loop DotProduct's y term loads the normal first where the original loads the
position first) in Android's text. The chain changes nothing for them: every probe below gives the same result with
main's GetColModel body.
- 1-47 unused ints at the function's top, or 1-39 at the start of the loop's block: no change at all, so it isn't the
  locals class.
- 5f3880 matches with one more early node in several places: brackets round `fRadius * fRadius`, round
  `vDiff.MagnitudeSqr()`, round the loop's whole sum or around the DotProduct call, or `f` split into
  `f = DotProduct(...); f += ds[i];`. Brackets round GetBoundRadius() or round `f` in the compare don't.
- 5f3970 matches only with brackets round its DotProduct call or the split form; brackets round the sum, the
  `radius * radius` products, `obscVal`'s product or the Abs test don't.
- libGTASA's columns give no brackets at 2152: rows 18 and 5 fit a tab-indented `if(f2 < fRadius * fRadius)`, and
  2160's rows 46/45 fit `const float f=DotProduct(vPos,normals[i])+ds[i];` with no brackets (r15c, helpers/clangcol).
  So none of the forms that match is backed by the original's text; the tags stay.

**Next:** the two sites differ by one C2 temp node in each function, and neither is the GetBoundRadius chain.
Something shared both functions inline the same way (GetPosition, ComputeEntityBoundingBoxPlanes ->
ComputeEntityBoundingBoxPlanesUncachedAll, DotProduct) is the next suspect. #2548's placement-only differences are
unaffected by this change.
