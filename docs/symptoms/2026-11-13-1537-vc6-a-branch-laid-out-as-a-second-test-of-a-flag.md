# VC6: a branch laid out as if the source tested a flag twice

Folded into docs/decompiling.md#vc6s-block-layout on 2026-11-14.

Family: flow

**Symptom:** RenderWare (VC6): the blocks are the original's but laid out in another order, or the return's epilogue
copy sits at the end of another arm: the original's failure arm is laid out last and ends in the epilogue's copy while
the success arm falls into the shared return (yours the other way round); or a compare's block falls into the work in
the original where VC6 lays the work out right after an earlier arm and the compare after the function's return; or an
error path returns its own `xor eax, eax` while the next test still branches to the shared `mov eax, reg` return. Plain
if/else forms, either way round, with returns in the arms or without, don't move it.

**Try:** set a flag where the first test decides, and test the flag once afterwards to pick the arms. VC6 threads each
path whose flag value it knows past the second test (`retarget known` in the `blocks` log, or a path that skips the
test), and the layout pass then `pull`s or copies the blocks into the original's order. Read the `blocks ... order` and
`copy`/`pull` lines of each form ([VC6's block layout](../decompiling.md#vc6s-block-layout)).

- `_rwD3D9Im2DRenderOpen` (7fb480) and `_rwD3D9Im3DRenderOpen` (80e020): `if (D3D_OK == Create...(...)) result = TRUE;`
  then `if (!result) Close(); else { declarations }` (9 and 425 bytes off with one if/else; in 80e020 the known TRUE
  also gets its own register, ebp, as the original has it).
- `RwD3D9SetLight` (7fa660, FAKEMATCH #1915 settled): `equal = _rwD3D9LightsEqual(...)` in the else of the growing test,
  then `if (!equal) { copy; return ...; } return TRUE;` (replaces an empty `else if` arm).
- `_NodeCreate` (806de0): the third error sets `result = FALSE` as the other two do, instead of returning, and the work
  goes under one `if (result)`: the known FALSE after the third error returns 0 through its own epilogue copy, the
  other errors go through the test to the shared `mov eax, ebp`, and the store keeps result in ebp (132 bytes off with
  Android's early returns).
