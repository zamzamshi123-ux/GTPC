# 2026-11-11: 36 more unreferenced copies, the getters of three to five bytes

**Done:** the byte sweep of [part 1](2026-11-11-0641-unreferenced-copies-by-bytes-part-1.md) again with copies down to
three bytes long, where it had stopped at six: 36 more match (`mov eax, [ecx + N]; ret`, `mov al, [ecx + N]; ret`, flag
setters and the like), with the same filters: one name for the bytes, the name at no other address, an emitter next
to the copy.

**Learned:** `404350` (`mov eax, ecx; ret`) has four alias rows sending `CVector::CVector()` to it, while lights.cpp
already places that name at `735fc0`; accepting it from ColStore.cpp compared clean and then failed the link with a
multiple definition. Check a name against `config/matched/` before taking an alias row's word for it.

**Decided:** the four `CPedModelInfo` getters it found stay for #94's claim.
