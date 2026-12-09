# 2026-11-15: recorded probes as whole-function tagged forms (probeacc)

**Done.** Went through every draft comment in src/Game and src/RenderWare for recorded probes that came close to a whole
match (pads, dummy locals, dead blocks, volatile, identical-arms `?:`), skipping drafts other agents held. Most of the
grep's hits were already accepted (CPlane::PreRender, AddAcquaintanceEvent, UpdateCarAI) or had a gap no probe came near
(80e270 187+, 75e5e0 79, 763310 71, 68dc60 47). Reproduced and extended the four closest:

- 816a80 `_rpMatFXD3D9VertexShaderAtomicDualRender`: rwtag's identical-arms `?:` is 4 bytes (0 masked); nothing on top
  of it, and no no-op argument form, takes the last round-robin turn.
- 436540 `CCarCtrl::UpdateCarOnRails`: asm4's 95 dead statements give 19 bytes; Interp's fstp against the DirXb movsx is
  left, and neither Interp's spelling nor the count's fine tuning moves it.
- 575130 `CMenuManager::PrintMap`: tvapply's 2d + k rule with d = 2 and 1-16 unused ints never reaches the window;
  the byte-neutral rewrites tried don't add to d.
- 426ef0 `CCarCtrl::PickNextNodeToChaseCar`: #2104's pad form (unused ints and an increment) gets to about 89 masked
  at best; ClosestNeighbour escaping puts its -1 in memory as the original does but leaves the rest.

**Decided.** No form is exact, so nothing is accepted; the measurements are in each draft's comment.

**Next.** PrintMap needs two more byte-neutral late-temporary removals (d = 4) ahead of the section loop; 816a80 needs
one generated-and-deleted scratch pick between the dispatch load and the matrix load; 436540 needs the fstp's
scheduling, read with the scheduler log, on top of the tagged dead block.
