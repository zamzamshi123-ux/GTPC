# 2026-11-06: CAnimBlendClumpData

**Done:** all 6 functions of `src/Game/Animation/AnimBlendClumpData.cpp` from source: 3 from #100 and 3 from #99.

**Learned:** `SetNumberOfBones` rounds up with `((size - 1) / 64 + 1) * 64`, where Android has `(size + 63) & ~63`. The same with
`>> 6` and `<< 6` folds into an `and`, and the division doesn't. The constructor clears the list link last. The `throw()` of #533
didn't get in the way of the constructor, as the definition doesn't repeat it.

**Next:** the rest of #99, once `AnimBlendHierarchy.h` is on `main`.
