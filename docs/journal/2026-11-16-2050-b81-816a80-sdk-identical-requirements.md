# 2026-11-16: b81, 816a80's SDK object is the target; two exact requirements

**Not matched.** `_rpMatFXD3D9VertexShaderAtomicDualRender` (816a80) is still 6 lines off (0 masked); the best tagged
form is still rwtag's identical-arms `?:` at 4.

**Checked first:**
- rpmatfx.lib's effectPipesD3D9.obj is byte-identical to the exe for this function (2160 bytes, 135 relocation fields,
  no other byte differs). So the object's code is the target, as with 80e270 (#2883).
- 0 masked against it, with relocation names and condition codes in the compare. So no statement, condition, immediate
  or callee is wrong. It's purely registers.

**Requirement 1 (the plain call):** the scratch picker (docs/symptoms/2026-11-15-0625-*) skips a register that holds a
live value, or is written while the temporary is live, and then moves past the register it took. So if eax were busy at
the matrix pick, the matrix, desc and the base raster would take ecx, edx and eax, which is the SDK object exactly. Only
the two pushes come between the load and the call, and VC6 evaluates arguments from the last, so no later use of
matFXData's eax fits there without leaving code. A redundant `uvAnim = &matFXData->...uvAnim` after the load (a comma in
the argument, or the matrix in a local) does give the matrix ecx. But VC6 keeps that store (1 masked), and with the
matrix in a named local desc is still eax.

**Requirement 2 (the `?:` route):** with dispatch or dispatchArg as the condition, an identical-arms `?:` makes dispatch
and the matrix coloured ranges. The rotor is then right from desc on. In the colour log, though, the `?:` result
prefers eax (`prefer: eax:1`, since its base dies at its def) and gets it, and dispatch takes ecx. The SDK needs eax
unavailable for the whole of the matrix range, so that it takes ecx and dispatch takes edx. These all give the same 4:
`if (dispatch) m = ...` re-assignments (VC6 CSEs the second load), a second `?:` on the dispatch argument, and the `?:`
on a local.

**Also 6:** inline helpers with unused expression parameters in any position; the helper on `&matFXData->...uvAnim`;
identical-arms `?:` in uvAnim's assignment (eight conditions); the uvAnim test as an empty then-arm, `!(== NULL)`,
repeated `&&`/`||`, or inline HasUV/IsDualUV tests (#2867's walk order); and `dispatch = dispatchArg` at five places.
With the test after the if/else it's also 6, because the log's `retarget known` threads it at IL time, before
registers are assigned.

Kit: `.wt/b81/build/b8/` (rv2.py prints the dispatch/matrix registers per variant; reg.sh; s1-s12 specs).
