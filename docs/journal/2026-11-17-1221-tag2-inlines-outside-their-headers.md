# 2026-11-17: tag2, inline bodies defined outside their class's header, tagged

**Done.** A sweep of src/ for out-of-class `inline`/`__inline`/`__forceinline` member bodies, and for file-static or
free inline helpers, each checked against libGTASA's DWARF (`../gtasa-android/tools/defsites.py`, the definition's
file and line and how many units have it).
- Of 162 out-of-class inline member bodies, 11 were already under a FAKEMATCH (#2103, #2977 and others) and 75 are in
  their class's own header or .cpp, nearly all where the DWARF has them: left alone. Those in their own .cpp where
  libGTASA has the body elsewhere or nowhere (Pad.cpp's CMousePointerStateHelper pair and ~CPad, PedIntelligence.cpp's
  GetPedDecisionMakerTypeInGroup, Entity.cpp's own GetBoundRadius) are left too, as the job's rule has it.
- Tagged, comment only, under one cleanup issue per class or header: CBaseModelInfo #3042 (GetBoundingBox in 27 .cpp
  files, IsVisibleFromDistance), CEntity #3043 (GetBoundRadius in 22, SetTypeVehicle, SetTypePed), CCamera #3044,
  CPad #3045, CPedModelInfo #3046, CPed #3047, CTimeCycle #3048, PedIntelligence.h #3049, CTaskSimpleFight #3050,
  CVector #3051, CVector2D #3052 (three operators in three files), CVehicle::ReduceVehicleDamage's second body #3053,
  StencilShadows.cpp's invented helpers #3054. 90 tags: 77 member bodies, 11 free operators,
  and 2 over StencilShadows.cpp's 4 helpers (its three one-liners share one).
- Moved: Renderer.cpp's own CGlass stub class and IsObjectGlass body (a copy of glass.h's) give way to including
  glass.h. TaskSeekEntity.cpp's invented `GetVehicleBoundRadius(CVehicle *)` gives way to Android's
  `m_pMyVehicle->GetBoundRadius()`, with the GetBoundingBox/GetBoundRadius pair every other user defines (now tagged
  under #3042/#3043 like theirs). The full build matches with both.

**Learned.**
- StencilShadows.cpp's three flag helpers aren't free to write out: in sub_70F950's `||` chain written out, its bytes
  change (1522 bytes from file offset 0x30ed5e). HasShadowTriangles written out at its two sites grows the unit past
  its slot (`cannot move location counter backwards`, 711dca over 711d90). So the helpers stand for something, likely
  member getters whose names aren't known.
- ColModel.cpp's comment says nothing on Android has DecompressTranslationFloat/CompressTranslationFloat, but the
  DWARF has both by those names, inline in CompressedFloat.h (lines 130 and 142, 3 units each). Left as it is (it's
  under #2103); worth a correction there.

**Not done.** No body was moved into a shared header: each is a count-window change (the comments at most of these
sites say which function flips), outside this job.
