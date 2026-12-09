# 2026-11-13: ch24, the near-miss pass carried on: copyAtomicGeometry, DrawSubtitles, FireSniper and Render match

**Done.** Carried on ch22's pass (2026-11-13-1346, which has the ranking) from 20fa69f9c, down its list of drafts
under 25 differing instructions, each read in the order: Android's text, the original's asm at the differing spot,
the pattern in matched code, the log for that spot, today's symptoms.

- `copyAtomicGeometry` (5dd100, PC_PlantsMgr.cpp, 29 bytes) matches: a walked copy of each triangle pointer, the old
  array's declared first. Nothing bent, no tag. There's no Android text for it.
- `CHud::DrawSubtitles` (58c250, 43 bytes) matches: the message's width and centre as Android writes them
  (`CTheScripts::MessageWidth * (RsGlobal.screenWidth / 640.0f)`), the widescreen SetScale's two arguments the same
  way (FAKEMATCH #2268, no Android text there), and the vital-stats x as the other branch's x in brackets plus
  HUD_X(40.0f) (FAKEMATCH #1766).
- `CWeapon::FireSniper` (73aac0, 730 bytes, with its funclet 848e20) matches: `vecShotVelocity *= 16.0f` in both arms
  of an `if (bFiredByPlayer)` (FAKEMATCH #2269).
- `FxEmitterBP_c::Render` (4a2c40, 1653 bytes) matches: each smoke limit as an if/else storing to the member in both
  arms, and `pRaster = pNewRaster;` ahead of `RenderBegin(pNewRaster, ...)` where Android has it after.
- `CGroupEventHandler::ComputeResponseLeaderEnteredCar` (5f8900, 221 bytes): unchanged, a note in its comment.
- `Resolutions` (745920): read, nothing compiled. `and ecx, 1 / test cl, cl` occurs nowhere else in the game's code
  (a byte-pattern scan of the built exe finds only this function and two library ones), so no matched source shows the
  form, and ch2's list covers what a pass would try.
- `CTaskComplexWalkAlongsidePed::ControlSubTask` (685170) was claimed by zsrv (s24, 14:24) and left alone.
  `CRenderer::ScanWorld` (554fe0) and `sub_45d060` weren't reached.

**Learned.** Four symptom files (docs/symptoms/2026-11-13-1451-*):

- Two arrays stepped by one index: the original's walked pointer is chosen by a walked copy of each, in declaration
  order, and the sign is the copy made ahead of the loop's entry test.
- A flag in a register that nothing reads is an `if` on it whose arms compile the same; where the register is next
  reused bounds where the `if` was.
- Integer instructions one place late through a whole block: fix the first one from the `sched cycle` lines and the
  rest follow; Android's own spelling of a scale (no outer brackets) was the form at one of the three sites.
- A limit popped into its member and compared from memory stores in both arms with the value written out twice.

Also: `Render`'s last instruction (a store on the other side of a call) was only the statement's place, and it showed
once the lengths were right; a draft thousands of bytes off can be two statements (as 2026-11-13-0627 says).
For 5f8900: the followers' copy is the only place SetTask(CPed *) is inlined with its compare, so the two "copies" the
earlier notes compare aren't two inlines of one body; the leader's site calls 5f7540.

**Decided.** The smoke limits and the walked pointers aren't tagged: each store, and the copy ahead of the loop's test,
is in the asm, and no form without them gives it. The equal arms in FireSniper are tagged though the asm proves a test
was there, as it doesn't say which statement it held (three placements match). The SetScale spelled without the macros
is tagged: Android's text has that form two statements further down, but not there.

**Next.** `CRenderer::ScanWorld` (554fe0), `sub_45d060`, then a re-rank. Worth a look with the new symptoms: other
drafts whose first difference is a callee-saved register that the original gives to a value nothing reads, and loops
over two arrays whose walked pointer is the other one.
