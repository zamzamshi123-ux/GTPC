# cl 13 colours a constant by VC6's weight rule, and splits a dropped one like a variable

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** a constant the original keeps in a register is an immediate in ours (or the reverse), and its `tv0` has
no `node` line, or a `node` followed by `memory`, or one `memory` and then a second `node` with `weight=1`.

**What cl 13 does** (C2.DLL 1072311b's pop loop, 1072a5b1, 1072a755; notes in ida/constreg/NOTES.md). It's VC6's rule
(11-15-2027), in the same code shape:

- A constant's `weight` is the sum, over its references, of the block's loop factor (1, 2, 4...) times 1 for a use whose
  other operand is in memory (`cmp [esi+0B0h], ebx`, `mov [m], bp`) and 0 for any other use (against a register, in a
  push, a compare with 0), less the loop factor for each load of it (the first, at the block that dominates its uses,
  and each reload a split adds). A variable's references cost 2.
- Ranges come off the list by `prio` (11-14-1113). At its turn a range with `weight > 0` is coloured if a register is
  still free. One with `weight <= 0` is never coloured except a variable at weight 0 in one block with more than two
  references. At `weight <= 0`, if `weight + 1 > 0` (a constant at 0) and a register it prefers is still free, it gets
  that register with weight 1 at once: the log shows `memory` and then the same `tv0` again with `weight=1` and its
  `prefer` register. Otherwise its first turn sends it to the end of the list (`memory`), and at the second it's split
  or left in memory.
- A range still in the list whose free registers have all gone is dropped (`dropped` line) when the next pick hands
  back ranges to spill. A dropped CONSTANT is split exactly like a variable, not turned into immediates at once (this
  corrects 11-14-1114): its pieces start at its load or at a reload (`mov ebx, 2` again, further down), get their own
  prio and weight, and a use left outside every piece is an immediate. A piece that ends up in memory is immediates.
  In CamControl every constant is dropped in the first pass; the pieces of 2, 6, 3 and 0x12 near its start come
  back with weights -4, 1, 0 (forced to its preferred edi) and 0.
- After colouring, a callee-saved register that holds only constants worth two or less is given back (11-15-2145).

So a constant's register is decided three times: its weight against 0 at its turn (and its preferred register at 0),
its prio against whatever takes its last register, and, for a callee-saved register of its own, the score of 3.

**Try:** read the constant's pieces, not its whole range, once its first `dropped` line is there. ida/constreg/kit's
relhook.py adds a `cval id=.. value=.. weight=..` line before each constant's `node`, which names the value a `tv0`
piece holds. A piece one memory use short (weight 0) is coloured only through a preferred register; a store of the
constant to memory in the piece's blocks is the cheapest way to raise it, a use against a register adds nothing.
