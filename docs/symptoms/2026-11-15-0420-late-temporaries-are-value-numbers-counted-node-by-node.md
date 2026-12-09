# C2's late temporaries are value numbers, and each one can be traced to its pass, node and line

Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.

Family: floats

**Symptom:** a loop's operand order depends on the numbers of two late temporaries (`[tv431+0]`, `[tv267+0]`), and no
one can say which statements make the temporaries between them, so probes are guesses (a bracket here +1, there +5).

**Try:** C2 makes every late temporary (kind 15) when it puts a new value in its value-numbering table (P2's `hash.c`,
101 buckets). The key is the opcode, the type and the operands' value numbers, and an add, a multiply, an and, an or or
an xor matches either operand order. A value already in the table makes nothing, so a repeated expression costs 0. The
passes run in this order. First one value-numbering walk over the whole function, tuple by tuple, with each sum's terms
in their sorted order. In that walk an operand read through a pointer, `[p+k]`, costs the address add (only if k isn't
0), an address entry and the load. Every other distinct operator node costs 1, so a bracket costs 1 (a `paren` node),
and a store costs an address entry plus one more after the walk. Then two short passes run, and then each loop's
optimiser: the unroller's induction expressions (the walking pointer is one of these) and a fresh numbering of every
copy of the body, where each node costs 2. Strength reduction comes last. tvN is the start of the first kind-15 pool
plus the temporary's place in that order. The pools are contiguous, but an extra early pool moves every tv by 32.
Once a probe has shown which temporaries decide the operand order, the order needs just one comparison. An operand
`[tvN+0]` ranks (N mod 4) × 4000h + 8, the higher rank goes first, and a tie keeps source order. A change after the
early temporary moves only the late one. A change before it moves both. Measure instead of guessing: the hook kit in
`~/.cache/gtasa-pc/ida/tvorigin/kit` (`tvhook.py` patches build/logging-cl only, `tvlog.py` prints `tvN <- pass, op,
tuple, line`) lists every late temporary. On #454 it showed that 5f3880 LiesInsideBoundingBox needs one more node
after `pos + 4`'s temporary and 5f3970 IsEntityBlockingTarget needs two. Both now match in Android's text with three
brackets that libGTASA's columns allow: `if (f2 < (fRadius * fRadius))`, `(pEntity->GetBoundRadius() *
pEntity->GetBoundRadius() + radius * radius)` and `float obscVal = (radius * 0.5f);`.
