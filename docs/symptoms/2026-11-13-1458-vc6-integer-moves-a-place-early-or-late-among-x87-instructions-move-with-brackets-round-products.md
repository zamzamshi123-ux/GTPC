# VC6: integer moves a place early or late among x87 instructions move with brackets round products or right-hand sides

Folded into docs/decompiling.md#vc6s-scheduler on 2026-11-14.

Family: order

**Symptom:** a RenderWare function (VC6, `/G5`) has every instruction of the original, the x87 ones in the original's
order, but a pair or a run of integer instructions (float copies done with `mov`, zero stores, a `switch`'s load) sits
one x87 statement earlier or later than in the original. `_rwMatrixIdentityError` (7f1590): `mov [esp+14h], edx;
mov edx, [eax+24h]` ahead of `faddp; fld st(5); fmul st(6)` where the original has them after, and another pair the same
way. `RwMatrixRotateOneMinusCosineSine` (7f1d00): six integer instructions (combineOp's load, `sub eax, 0`, three zero
stores, the flags) all after up.x's `fsub`, where the original has four after right.z's and two after up.x's. Statement
order doesn't move them: the position's and flags' statements anywhere among the nine axis statements (10000 places)
give the same bytes.

**Try:** brackets, which make `paren` trees and change nothing else. In `_rwMatrixIdentityError` brackets round two
products of the first sum (`error_x * error_x + (mx->y * mx->y) + (mx->z * mx->z)`) moved both pairs one place later
and matched it: the only one of the 4096 ways of bracketing its twelve products that does (FAKEMATCH, #2274). In
`RwMatrixRotateOneMinusCosineSine` brackets round the first row's three right-hand sides
(`mRotate.right.x = (((RwReal)1) - vLeading.x);` and the next two) moved the run up one place, 55 bytes off to 27, with
all three needed (any two give 51) and brackets on the other six rows changing nothing; the last place wasn't found.
So where the integer instructions go depends on the trees of the first statements of the block, not on the statements
next to them or on where the integer statements are written.
