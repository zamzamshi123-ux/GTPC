# 2026-11-18: #2799, natural forms for _rpD3D9SkinGenericMatrixBlend2Weights's sums (none matches)

**Done:** tried about 15 natural texts of `_rpD3D9SkinGenericMatrixBlend2Weights` (7ca410) against the exe with
`try-func.py --diff`, and read VC6's commute log for the closest one. The function and its FAKEMATCH tag are unchanged.

**Learned:** written with the general blend's own sum macros, and with the weights read through `matrixWeights =
&matrixWeightsMap[i]` as the general blend and Android read them, the function's integer code is the object's and the
one-bone point sums are exact. The 123 bytes still off are float order only, from the one-bone normal on. That's
where #2762's macros need volatile reads too. The table of forms is in
[symptoms/2026-11-18-2050](../symptoms/2026-11-18-2050-vc6-2weights-through-the-general-blends-macros-is-integer-exact-and-off-only-in-float-order.md).

**Decided:** notes only (Refs #2799). Moving the general blend's macros into this function would swap one invented
text for another (#2762's), so it's only worth doing once those macros have a natural form.

**Next:** #2762 and #2799 are probably one problem: a natural text for the normal sums that loads the operands
VC6's ranks put second. Once #2762 has one, try it here with `matrixWeights` before searching again. #2715 (the
one-bone blends) may share it too.

**Tooling:** `tools/logging-cl.py` failed with `PermissionError` deleting a read-only `C2.DLL` left in
`build/logging-cl/BIN.partial`. Removing that folder fixed it.
