# 2026-11-07: CAnimBlendAssociation

**Done:** 27 functions of `src/Game/Animation/AnimBlendAssociation.cpp` from source: 20 of #99, the rest of that chunk having gone
with `CAnimBlendClumpData`, and 7 that `functions.csv` gives to #98 (4ce940 to 4cea50), as they're the association classes'.

**Learned:** `CAnimBlendAssociation`'s flags are read as bitfields too, as `CAnimBlendSequence`'s are: `shr ecx, 0Eh`, `test cl, 1`
for the anim block's reference. The label `dwClumpAnimExtOffset` failed the name check from any file that doesn't define it,
so it's `ClumpOffset` now, as Android has it.

**Decided:** the bits with no name on Android are `m_bUnknown<mask>`, placeholders in the same union.

**Next:** `AnimBlendNode.cpp` (#101) and `RpAnimBlendClump.cpp` (#108), which are ready and only wait for these headers.
