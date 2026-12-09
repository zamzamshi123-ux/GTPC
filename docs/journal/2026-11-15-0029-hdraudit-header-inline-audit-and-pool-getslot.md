# hdraudit: every widely used header inline against libGTASA; CPool::GetSlot's if/return

From main at 22c0ab356.

**Audit** (nearmiss/header-inline-audit.txt, helpers/hdraudit/): every inline that libGTASA's DWARF and our r15c-compiled
game units (285 of 360) both inline, compared by placement (in the class / after it) and by the rows of all inlined
copies per line, ranked by our callers. Line breaks alone don't count (cl 13 doesn't see them: the CVector constructor
is one line in the original, three here, same statements). The top statement-shape difference was CPool::GetSlot (168
callers): the original's if/return after the class, ours an in-class ternary. Next: placement-only differences
(CModelInfo::GetModelInfo 405 callers, CGeneral::GetRandomNumberInRange, CPedIntelligence's task getters, CPlaceable's
setters, CWorld's sector getters, the rest of Pool.h), then expression-shape ones (CTimer::GetTimeElapsedInMilliseconds,
CPathNode::GetCoors). Collision check: no open PR or claim on any of them in the last 6 hours.

**Done**
- `Pool.h`: GetSlot is the original's if/return (in the class). 5ef710 `CPedAttractorManager::RestoreStuffFromMem`
  matches (its long draft history replaced by a note); the only flip, 586110 `CRadar::DrawRadarSection`, matches again
  with Android's `TransformRealWorldToTexCoordSpace` (`texCoord /= 500.0f;`), so that FAKEMATCH (#2503) site goes.
- try-func --all 0 failed, build matches, --nonmatching builds, check-relocation only the 9 known Radar bytes.

**Measured, not kept**
- GetSlot after the class (the original's placement): +2 symbols in every unit from Pool.h on; 55a780, 5bd830 and
  5f8180 flip. With 0-34 extra declarations after Pool.h: 55a780 matches at +1, +3, +4, +7..+9, +11, +15, +23..+26,
  +30..+34 more; 5bd830 from +14 more; 5f8180 never; Camera.cpp's 518500/51a740/51b120 fail from +1 more. With `else`
  or without, `inline` or not: the same.
- #454 under the new GetSlot: LiesInsideBoundingBox and IsEntityBlockingTarget in Android's text stay 4 bytes each
  (they don't call GetSlot); also with the original's CEntity::GetBoundRadius chain
  (`CModelInfo::GetBoundingBox(m_nModelIndex).GetBoundRadius()`, the DWARF's inlined calls; ours goes through
  GetColModel in 21 units).

**Next**
- The original's Pool.h has 16 template members after the class: +2 symbols each. Moving them needs a set of real
  DWARF changes elsewhere that keep 5f8180's ctor at 7 mod 64 - a whole-header campaign, not one inline.
- CEntity::GetBoundRadius is written through GetColModel in 21 units where the original inlines GetBoundingBox(int) ->
  GetModelInfo -> CBaseModelInfo::GetBoundingBox -> CBoundingBox::GetBoundRadius (Entity.h:512, after the class).
