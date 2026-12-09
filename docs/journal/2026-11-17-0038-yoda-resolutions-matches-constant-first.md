# 2026-11-17: Resolutions (745920) matches with a constant-first flag test

**Done:** `Resolutions` (745920, osw.cpp) matches and is accepted, written `if (0 != (vm.flags & rwVIDEOMODEEXCLUSIVE) && ...)`,
tagged FAKEMATCH (#2978). Its long draft comment is cut down to what the form needs (the old notes are in git history and in
#2978). Before it, 4 probes on `CVehicleModelInfo::PreprocessHierarchy` (4c8e60) left it at 155 bytes: a `void *pNull` local
for the second loop's NULL test, `pFrame` for that test with `!= NULL` on pParentCloneAtomic, pAtomics at function scope (178)
and `!= NULL` / `== 0` on the wheel block's tests. Nothing written there.

**Learned:** cl 13 narrows `x & 1` tested in a condition to `test al, 1` on a byte load whenever the constant is on the
right, but with `0 != x` it keeps the dword load and `and` and tests the byte (`test cl, cl`). `0 < x` gives the same
code with a signed jump, and a unary minus blocks the narrowing too but stays as `neg`. Probes that got there: about 50 forms
in five batches (casts to 16-bit and 64-bit types, float, constant locals for a shift, divide or multiply, which fold early,
unary operators and compares). Symptom file: 2026-11-17-0038-a-constant-first-compare-keeps-a-masked-load-dword-wide.md.

**Decided:** FAKEMATCH rather than plain match: the function is PC only, so nothing backs the order, even though the
game's task code (Android's text) uses this style.

**Next:** the same lever may help any draft whose diff starts at a byte-narrowed flag test with registers one turn off
after it. 4c8e60's second loop compares against a zero register (`cmp eax, ebp` for `test eax, eax`), a different
symptom; `NULL == assoc.pObject` was tried there before and didn't move it.
