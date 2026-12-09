# Between register allocation and the late pass, only edge blocks and tail calls make a jump, and a dead jump is deleted

Family: flow

**Symptom:** a function's layout needs a jump-only block J right after another block's `jmp`, for the late layout pass
(`10761e35`) to pull its target up behind it. J isn't in the list at `order regs`, and you want to know which pass after
register allocation could have made it, or turned something into it.

**What makes a jump there.** A scratch C2 (hd21's hooked copy plus a dump, `scratchpad/hd24/c2/hook.py`, `HD24_LD=<site
mask>`) prints every tuple, with its address, kind, opcode, label or target number and source line. It does this before
register allocation (`107bb3ff`), before `1075632d(0)` (`107bb441`), before `1075632d(1)` (`10756f03`) and before the
late pass (`10756f31`). A tuple with a new address is a new one. Over `CRoadBlocks::GenerateRoadBlocks` (4629e0), three
variants of it and 13 toys, only two things made new jump tuples:
- **Register allocation's edge blocks.** An edge block goes right before its target. When several go to one target
  they stack there, and each one that isn't next to the target ends in a new `jmp` to it. In 4629e0 the paired search's
  `fstp st(0)` blocks before its latch are like this (`L50362: jmp L46196`, `L50366: fstp; jmp L50368`, `L50367: fstp`).
  When the block before the target used to fall into it, a `jmp target` is put at its end, ahead of the edge block. In a
  toy loop, `jmp L344` went after the latch and the edge block came between it and the exit. Once the edge block's moves
  go, that `jmp` goes to the next instruction and is deleted.
- **The tail call.** Between `1075632d(0)` and `1075632d(1)`, `call f; ...; ret` at the end becomes `jmp f`.

Cross-jumping (`1075632d(1)`) and the jump optimiser make labels only. A `merge sunk` or `merge tail` remnant (the
deleted copy's own `jmp`, sent into the kept copy) is an old jump given a new target. It can outlive the optimiser if a
`jcc` or a table still reaches it: in toys, `L286: jmp L336` stayed behind a `je L286`, and a switch case's `L320: jmp
L348` stayed too. Only `skip` folds one, and only when it comes right after a `jcc` over it (hd2's store copy after the
first outer test).

A dead jump is deleted. hd21's J (the probe's jump made a bare `jmp STORE` after the Width arm's `jmp INC`, with no
label) gives the original's layout when it's put in before the late pass (`HD21_JAT=8`: 0x959 bytes, 0 blocks out of
order). Put in before `1075632d(1)` (`HD21_JAT=7`), it's deleted as dead code and the draft's order comes back (0x952, 5
out of order). Before `1075632d(0)` (`HD21_JAT=6`), C2 fails with C1001.

**Try:** so a J that a late pass deletes can't come from anything before `1075632d(1)`, and nothing after register
allocation makes a new jump away from an edge block's target. For 4629e0 that leaves one route. J is the remnant of a
copy that sat right after the Width arm's `jmp` at `order regs`: `store; jmp SCRIPT`, a second copy of the else store.
An outer test's `je` still reaches it, and cross-jumping (`sunk`, against the store that falls into the script road
block) deletes it, leaving `Q: jmp STORE`. Nothing after a `jmp` gets `skip`, so it would live to the late pass. The
pull then leaves Q's label in front of the store, so both `je`s reach the same address, as in the original. So the
question is the one rb1, hd3 and hd13 hit. What puts a block that the outer tests reach right after the Width arm in the
reverse postorder, and keeps it in the loop's span through three loop passes, without changing the loop's code? A store
copy per outer test (`if (!A) store; else if (!B) store; else {...}`) puts each copy right after its own test (hd2), so
it gives the draft's bytes (0x952). Nothing at the Width arm's end fits. The original's arm ends in its call, the
`mov ebp` reload and the increment's copy, and a statement there that cross-jumping removed would send the arm's own
`jmp` into the other copy.
