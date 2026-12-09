# 2026-11-18: #2762, natural forms for _rpD3D9SkinGenericMatrixBlend's sum macros (none matches)

**Done:** tried about 22 compiles across 7 natural texts of `_rpD3D9SkinGenericMatrixBlend` (7c9da0)'s sum macros with
`try-func.py --diff`, and read VC6's commute log (`logging-cl.py --vc6`) for the bare form and the closest one. The
function and its FAKEMATCH tag are unchanged.

**Learned:** with bare sums, the one-bone normal x line is already the object's. The y and z lines are off because the
normal's y and z reads are address temporaries made after the matrix row's, which outrank them mod 4. The SDK's own
`RwV3dDotProduct` on a matrix row (`(const RwV3d *)&m->_r1`) gets to 130 bytes with the tagged points. That's the
closest natural form, but it puts the matrix first in every product, whichever argument comes first. The table is in
[symptoms/2026-11-18-2132](../symptoms/2026-11-18-2132-vc6-general-skin-blends-normal-y-and-z-lines-need-the-normals-operand-first-and-no-natural-text-gives-it.md).

**Decided:** notes only (Refs #2762). None of the forms gives the object's operand order in the normal y and z lines
without volatile reads.

**Next:** this is still the problem #2799 has (its 123 bytes off start at the same normals). If a text is found, try it
in both functions. Things not yet tried: other SDK vector macros that bracket only one operand, and forms whose
temporaries for the normal's reads are made before the matrix row's in the same statement.

**Tooling:** `logging-cl.py` again failed with `PermissionError` on `build/logging-cl/BIN.partial/C2.DLL` (read-only
copy), even when run with `--help`. Removing that folder after `chmod -R u+w`, and running with `--vc6`, worked. Under
Git Bash, `MSYS_NO_PATHCONV=1` is needed so that `/Ob2` and `/d2Fg...` aren't rewritten as paths. `python3` here is the
Store alias: run `python` from `Python312` instead.
