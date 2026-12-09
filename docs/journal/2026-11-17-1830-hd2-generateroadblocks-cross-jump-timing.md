# 2026-11-17: hd2, GenerateRoadBlocks (4629e0): when the cross-jumper runs (notes only)

**Done:** for `CRoadBlocks::GenerateRoadBlocks` (4629e0, #54), checked whether a cross-jump (tail merging) could leave
the jump-only block the late layout pass needs right after the Width arm. Made two more copies of the logging C2 beside
rb1's NOLAYOUT one: one with the jump optimiser's call at 10756f03 given eax = 0 (no cross-jumps), one with that call
nopped. Both also skip the late pass. Compiled the draft and three variants with them. No source change. The draft's
comment has the note.

**Learned:**
- The order in C2's driver 10756ee4: the reverse postorder and the loop pass come before register allocation
  (`order regs`). Then the jump optimiser runs at 10756f03, with cross-jumps in its second round, and the late pass
  runs at 10756f30. With no cross-jumps and no late pass, the listing is `order regs` exactly. The else arm's store
  sits after the increment's `jmp` and falls into the script road block.
- Cross-jumps delete and retarget code, but they move no block. The one exception is the `tail` rule of 107885f4,
  which moves the copy it keeps to just before a label that follows a jump, so the copy falls into that label. On
  this text they only touch the InOrOut = false stubs, the paired search's tests and the loop's line 989, never the
  Width arm. So any block after the Width arm has to be there at `order regs` already. The cross-jump can't put one
  there.
- The jump-only remnant isn't strictly needed. A store copy laid after the Width arm and ending in `jmp` to the
  script road block would get that block pulled up behind it, giving the same final order and CFG. It has the same
  placement problem, though.
- The store written in both failing arms (`if (!A) store; else if (!B) store; else {...}`) lays the first copy right
  after the first test, because the walk takes a jcc's target first and so lays a fall-through arm first. The `tail`
  merge turns that copy into a `jmp`, and the jump optimiser's `skip` folds the `jmp` into the test before the late
  pass. So a remnant only survives where an unconditional `jmp` comes before it, as after the Width arm. Same bytes.
  Adding a `Pick` flag threaded to a `goto` to the second copy at the Width arm's end changes nothing: the `goto`'s
  test folds before the ordering.
- libGTASA: no line appears in two places at the Width arm or after it (225, 226, 228, then the paired loop at
  237:12). There is no inlined subroutine of the function's own. Android's text differs from the draft only in forms
  already tried.

**Decided:** notes only. Nothing invented kept.

**Next:** none from the cross-jumper. What's missing is still the ordering: a block reached only from the outer
tests, laid after the Width arm at `order regs`.
