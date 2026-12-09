# 2026-11-16: w16b, CProjectileInfo::Update matches; 816a80's volatile search

**Done.** `CProjectileInfo::Update` (738b20) matches, with three FAKEMATCH tags (#2820):
- the water test's `pProjInfo->RemoveFXSystem(false)`;
- vecTestPos and fx/fy/fz declared without their DWARF values;
- tg738's `if (1)` round the teargas arm's body.

Android's active test `!pProjInfo->m_bProjectileActive` came back, and it's backed: on its own it fixes the loop top's
`i * 9` and the counter's register. The FX removal through pProjInfo restores pProjInfo's home slot (196 -> 7 lines). The
missing initialisers fix moveVec's Magnitude order and the two alignment pads (7 -> 0). Symptom 2026-11-16-1008.

**816a80** (`_rpMatFXD3D9VertexShaderAtomicDualRender`) is still 6 lines (0 masked). I wrote a greedy volatile-read search
like asm22's, at build/w16/gv.py in the worktree. No single read of the 100 that compile goes below the base. The
uvAnim read in the call is the only one with the SDK's registers (3 masked: the reload is kept). A dead-arm `?:` (VC6
folds it before it allocates registers) and uvAnim assigned inside the test both leave 6. The requirement is unchanged:
a reload of uvAnim's slot at the call, which a later pass deletes.
