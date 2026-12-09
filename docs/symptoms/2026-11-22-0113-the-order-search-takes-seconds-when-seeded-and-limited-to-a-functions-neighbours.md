# The order search takes seconds when seeded and limited to a function's neighbours

Family: tools

**Symptom:** for #3750, ord's definition-order search (move one function anywhere, keep the move if the hold-back model
of [2026-11-21-2244](2026-11-21-2244-cl-13-emits-a-function-after-the-files-others-when-it-waits-for-a-callee-or-an-inline.md)
predicts fewer functions out of place) didn't finish on Vehicle.cpp's 172 functions, and osw.cpp's reorder didn't
compile (`'FreeVideoModeList' : undeclared identifier`). Camera.cpp's reorder flipped Process_DW_HeliChaseCam (51a740)
and hud.cpp's stopped build.py (`isn't in a data section`).

**Try:** start from the model's best of the current and the address order, and try each function only just before or
after its callers, its callees and its two neighbours by address on each side; after that converges, one pass of the
any-to-anywhere moves, for fewer functions moved at the same count. Vehicle.cpp took 3 s to reach 63 out of place
(from 109; the full pass then took 160 s more to bring the functions moved from 105 to 65 at the same 63), Camera.cpp
7 s for 71 (from 131). The model can't do better on Vehicle.cpp: refitted to the new object it predicts 61 and the
compile still gives 63. osw.cpp's errors were the splitter's, not the source's: a definition written `extern "C" char
**GetVideoModeStringArray_()` was taken for an `extern "C"` block, so it stayed in place while FreeVideoModeList, which
it calls, moved below it. Taken as a function (only a bare `extern "C"` before the `{` is a block), osw.cpp goes from
30 out of place to 3 with no declaration added. Camera.cpp at 71 kept every byte, Process_DW_HeliChaseCam included: a
different order from ord's 72, so which functions sit above the pinned symbols, not the move as such, flipped it there.
Moving definitions renumbers a file's function-static guards (`?$S16@?4??DrawBustedWastedMessage@CHud@@SAXXZ@4IA` comes
out as `?$S17@...`, and 14 of Camera.cpp's): the guard's number changes with the definitions' order, while its scope
part (`?4`) stays, so each config/data/ row can be renamed by matching the name after the first `@`.
