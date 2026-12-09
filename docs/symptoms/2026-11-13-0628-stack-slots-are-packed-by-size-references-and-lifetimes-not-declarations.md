# Stack slots are packed by size, references and lifetimes, not by declarations

Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.

Family: locals

**Symptom:** a draft has the original's instructions and only stack offsets differ: two locals swapped, a local
sharing a slot with other locals than the original's, or whole groups of slots in another order. Declaring the locals
in another order, or in other blocks, moves nothing.

**Try:** log the frame (`python3 tools/logging-cl.py ... /d2Fgout.log`, the `frame` lines,
docs/decompiling.md#the-stack-frame) and work out the original's offset for each local from the diff. cl 13 lists the
variables still in memory by size (smallest first), then by how many operands refer to them (most first), then by
which reached that count first; packs each into the newest slot whose variables are all dead while it's live; and,
when the new slots come to more than 128 bytes, sorts the slots by references times 1000 over size. So what moves a
slot is a reference count or a lifetime, and the source's lever is whatever changes those: which variable a value is
kept in, a value stored and read back, a statement that extends a local's life. A slot the original has lower in a
sorted frame needs a higher `key`; a variable the original has in an earlier slot needs more references or a conflict
with the slot it took. `CBike::ProcessControl` (6b9250) and `CPed::ProcessEntityCollision` (5e2530) were read this way:
in both, a value the draft kept in a local of its own is kept in another local in the original (the steer limit's
product in `fAdhesiveLimit`, the landing speed's 2D magnitude in `fHitGround`), which gives that local the references
that put every variable in the slot the original shares it with. In the first that's the whole frame; in the second
one slot's key is still a reference short (22 to 8 bytes where the original's order needs 23), so it stays a draft in
its old form.
