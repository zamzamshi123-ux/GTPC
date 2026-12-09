# 2026-11-17: rb2, GenerateRoadBlocks: edges threaded after the ordering, and the loop pass (notes)

**Done:** for `CRoadBlocks::GenerateRoadBlocks` (4629e0, #54), followed rb1's next step: looked for a construct that
gives the Width arm a successor at ordering time which later threads away, leaving the jump-only block the late pass
needs right after the Width arm. Used the NOLAYOUT logging compile (rb1's recipe) on the real file and a small replica
of the function's branch shape (about 4 s a compile). No source change; the draft's comment has the note.

**Learned:**
- The optimiser folds a repeated test before the ordering: the same int or float compare twice (operands swapped
  too), and a float compare of a constant stored on the same path. A dead `goto` behind such a test never reaches
  `order regs`.
- A value merged from two paths survives: `Pick` set to 1.0f or 0.0f by the Width test, then `if (Pick > 0.5f)
  {Width arm} else if (Pick < -0.5f) goto X; else {paired}`. `retarget known` threads both paths, and the code is the
  draft's again.
- That threading runs AFTER the reverse postorder. In the replica, the init loop reached only through such a `goto`
  was laid out after the main loop's increment instead of after its own test.
- The loop pass (`1070ce76`, `loop_compact_body` `107408e1`) moves any block first reached that way which leaves the
  loop to the end of the loop's span, just before the increment. The jump optimiser then deletes it once threading
  has left it dead: it is still in `order regs` but gone from the pre-layout listing. A live copy of the else arm
  reached that way also lands before the increment.
- So no block reached from the Width arm at ordering time can end up as the jump-only block between the Width arm and
  the paired search. Together with rb1's result (blocks reached from the outer test are laid out last), neither
  ordering-time route gives the original's layout.

**Decided:** notes only; nothing invented kept.

**Next:** the jump has to appear after the ordering and survive the jump optimiser: a cross-jump remnant still
referenced at the late pass, or a block the loop pass places at a loop span's end that is the Width arm's.
