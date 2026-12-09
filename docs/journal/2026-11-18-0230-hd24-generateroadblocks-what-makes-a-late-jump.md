# 2026-11-18: hd24, GenerateRoadBlocks (4629e0): what makes a jump after register allocation (notes only)

**Done:** for `CRoadBlocks::GenerateRoadBlocks` (4629e0, #54), I looked for the pass that made hd21's J (a bare `jmp
STORE` after the Width arm's `jmp INC`, which gives the original's layout when put in before the late pass). I added a
tuple dump to hd21's hooked C2 (`scratchpad/hd24/c2/hook.py`, `HD24_LD=<site mask>`) and ran it at four points: before
register allocation, before `1075632d(0)`, before `1075632d(1)` and before `10761e35`. The runs covered the draft, three
variants of it (a store copy per outer test, the Width arm left by `goto` to the loop's end, and a `goto` from the arm
to the else store) and 13 toys (tail merges with fallen-into and jumped-into copies, `sunk`, a switch, loops with
`continue` arms and an else store, register edge blocks). I also reran hd21's J mode at the earlier sites.

**Learned** (docs/symptoms/2026-11-18-0230-*):
- Between register allocation and the late pass, new jump tuples come from only two places. One is register
  allocation's edge blocks: a block that isn't next to its target ends in a `jmp` to it, and the block that used to fall
  into the target gets a `jmp` there. The other is the tail call (`jmp f`) made between `1075632d(0)` and `(1)`. On the
  draft, neither jump optimiser run makes a single new tuple.
- Cross-jumping makes labels only. Its remnants are old jumps given new targets, and one that a `jcc` or a table still
  reaches stays to the late pass unless `skip` applies.
- hd21's J put in before `1075632d(1)` is deleted as dead code, and the order goes back to the draft's (0x952, 5 out of
  order). Put in before `1075632d(0)`, it makes C2 fail with C1001.
- So the only way J can arise is as a cross-jump remnant: a second copy of the else store (`store; jmp SCRIPT`), still
  reached by an outer test, lying right after the Width arm at `order regs`. That brings back the open question of what
  puts it there in the reverse postorder and keeps it there through the loop passes. A store per outer test lays each
  copy after its own test (0x952). No statement at the Width arm's end fits the original's arm.

**Decided:** notes only. The draft's comment block gets the summary. No source form was found, so nothing to tag.

**Next:** the remnant route needs the reverse postorder to put a copy of the else store after the Width arm, which
takes an edge from the arm to it. That edge has to live through the first loop pass (right after the ordering) without
the copy leaving the loop's span, and be gone by register allocation. hd14's late-folding tests (`flags`, `thread`)
are the only known way to remove an edge that late. A re-test those fold that sends the arm to a store copy and
otherwise back to the latch is the shape to check, with `HD24_LD=480` on the hooked C2.
