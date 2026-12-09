# A small helper the original calls, placed after its caller, came from another source file

Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.

Family: calls

**Symptom:** the original calls a small function out of line where our build inlines it whatever form the call takes,
and the logging compiler gives it an `early` cost under `inlS + 5` (14) or a weight nothing natural lifts past `inlT`.
Look at where the helper sits: cl 13 emits a function only after every callee whose body it can see, wherever that callee
is defined in the file (moving `D3D9RenderNotLit` and `sub_5daac0` below `CustomPipeAtomicSetup`, the file's last
function, still put their sections ahead of `CCustomCarEnvMapPipeline::CustomPipeRenderCB` in the object). The original
has the callback at 5d9900 and the four helpers it calls (5da640 `D3D9RenderNotLit`, 5da6a0 `D3D9RenderPreLit`, 5da790,
5daac0) after the file's last function (5da610), so the callback couldn't see their bodies: they were in a source file of
their own, which also explains why the building pipelines call the same two render helpers.

**Try:** when a called helper's address comes after its caller's, and after the caller file's other functions, expect it
in a separate file rather than a cost to fix. With the helpers kept out of line (`#pragma auto_inline(off)` as a probe)
`CustomPipeRenderCB` went from 117 normalised instructions off to 88, the rest being its frame. A fix needs a new source
file whose name isn't known, so it's left as a note for the maintainer. A different case, where weights do decide:
`CPedPath::CalcPedRoute` (453690) keeps `PossiblyAddThisNode` a call only with all three loops ahead of the search written
as `while` (weights 55 to 91/111, 583 instructions off to 47), and the weights move in steps of about two (38 or 78,
55, 64 or 91, never between), so `AdvanceCurrentScanCode` after the first loop is pushed out of line with it; 144 loop
form combinations found no form that splits them as the original does.
