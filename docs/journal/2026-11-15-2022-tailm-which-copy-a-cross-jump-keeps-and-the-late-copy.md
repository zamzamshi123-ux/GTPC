# 2026-11-15: which copy a cross-jump keeps, and the late layout pass copying it back (tailm)

**Done:** I ran 15 small functions through the logging compiler with #2539's jump-list hook installed (call tails,
`return` copies, switch arms, compare-chain switches with the cases in either order, and `||` arms laid out late), and
compared the merges, the late pass's `copy` lines and the final code. The IDA reading of the driver stopped at the
first disassembly call: the classifier gave no verdict, which counts as refused. The pass order therefore comes from
#2602's earlier reading and from the logs.

**Learned:** see docs/symptoms/2026-11-15-2022-*.
- `merge sunk` keeps the copy that falls into the label, which is the last in layout.
- `merge tail` keeps the jump attached last, which for plain returns and breaks is the last in source, whatever the
  layout. A compare-chain switch written 1, 2, 3 or 3, 2, 1 keeps case 3's copy or case 1's.
- After the jump optimiser, the late layout pass copies any block of at most 20 bytes back in place of the `jmp` to
  it, calls included. #2231's "no call" doesn't hold for plain, `__stdcall`, pointer or EH-frame calls.
- So a short merged tail comes back in every arm, and the choice of copy shows only where a whole block went: case
  labels and table entries, and the jcc's of if-arms that run to the exit.

**Decided:** no draft changes.
- 627600 is claimed by Almamu's asm3 (20:08 UTC). The late copy can't help it anyway: FIXED_RHS's table entry is
  moved into the kept copy and leaves no `jmp` to copy back, so #2539's requirement stands.
- 6ee5a0's tails are 92 instructions long, so the late copy doesn't apply. Its gap is the sunk region's registers.
- 68dc60's gap is the place of its store block, not which copy is kept.

**Next:** find what sets the `copy` line's `call=1`, by reading `1075f35f` and the code round `107623da` in IDA if a
later agent's calls go through.
