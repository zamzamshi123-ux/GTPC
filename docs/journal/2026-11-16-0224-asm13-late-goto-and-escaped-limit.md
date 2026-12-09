# 2026-11-16: asm13: notes on sub_45d060 and DrawTriPlants

**Done.** No code changes, only notes in two drafts' comments.

- `sub_45d060` (45d060, 1 masked): mode 2 needs a block end after the pos copy that leaves no code. I tried a label
  there kept by a late-folded `if (bDebug) goto CopyRest;` (placed after Up's Normalise, before the pos copy and before
  pos.z). It's still 5 bytes, and the block log's `order regs` line has no label there: the blocks join again once the
  flag folds, before register allocation. So whatever ends the block has to survive to the jump optimiser.
- `CGrassRenderer::DrawTriPlants` (5dad00, 79 masked): the limit the loop re-reads every trip is an address-taken
  parameter (#2682's rule). `if (0) { EscapeTriPlantLocals(&numTriPlants); }`, #2712's escape to a declared function,
  keeps TriIdx counting up in its slot and compared with numTriPlants re-read from [esp+54h], as in the original. The
  walking pointer is still one where the original has three (81 masked; 73 with v2 and v3 escaped as well).

**Next.** 5dad00: with the limit's form known, what's left is the three-pointer refusal zsrv's notes describe.
