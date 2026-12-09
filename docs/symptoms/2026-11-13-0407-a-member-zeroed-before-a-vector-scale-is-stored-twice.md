# A member zeroed before a vector scale is stored twice, and moves the frame

Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-15.

Family: order

**Symptom:** `mov [v.z], 0` twice, once before a test and once inside the block it guards, next to `v.x *= 0.5f; v.y *=
0.5f;` with no multiply for z, where Android has `if (cond) v *= 0.5f; v.z = 0.0f;` (one store, after). The draft is the
same size but one whole-function frame layout off: two `CVector` locals sat 12 bytes from the original's slots, and
with them a float and three bools (about 1,000 of its 2,200 instructions differed by a stack offset only).
`CPhysical::ApplyCollision(CPhysical *)` (548680), the branch where only the other entity is a ped.

**Try:** write the zero first, `v.z = 0.0f; if (cond) v *= 0.5f;`: cl folds `0 * 0.5` and stores the zero again inside
the block. That one statement order put every slot where the original has it, so when a draft's frame differs by a
constant for some locals, look for a small source difference in a statement that uses them before trying declaration
orders or dead locals. `ApplySoftCollision(CPhysical *)` (54a2c0) has the same statement (#1932 found it there).
