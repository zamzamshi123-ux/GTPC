# A test the scheduler hoists above a store isn't cross-jumped; one shared test is

Family: flow

**Symptom:** in a VC6 (RenderWare) function, one path ends in a bare `jmp` into ANOTHER path's `test eax, eax; jge
<return>; jmp <fallback>`, while ours gives that path its own `test; jl; <epilogue copy>`. The other path has a store
just ahead of its test (`IB3DOffset += numIndices;` in rxD3D9SubmitNode, 80e270), and in ours the scheduler puts the
`test` ABOVE that store, so the two tails differ and nothing is merged; a volatile store or one more statement in that
block leaves the test above the store all the same. In the original the test comes after the store, i.e. it was in a
block of its own.

**Try:** both paths assign the result, and ONE `if (SUCCEEDED(hr)) return TRUE;` follows the if/else-if, with
`HRESULT hr = E_FAIL;` so that the failure paths don't test an unset value. VC6 threads the constant through the test,
so the failure paths still jump straight to the fallback and the initialiser's value never shows (any constant gives
the same bytes); with NO initialiser the failure paths run through the test (hr kept in memory), which is different
code. 80e270: 226 -> 223 bytes, 67 -> 59 instructions with registers and esp slots masked, the epilogue copy gone.
