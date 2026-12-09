# A tie between two reference temporaries: count the whole function's named locals, and try one fewer as well as more

Folded into docs/decompiling.md#operand-order on 2026-11-14.

Family: floats

**Symptom:** a float product or sum has two operands of the same kind, each read through an inline's reference
temporary: a `DotProduct` argument's `$T`, or a copy of `GetPosition()`. The `commute` line puts them the other way
round from the original, and unused valued locals at the top fix it (FAKEMATCH #1153, #831, #1270, #2099). Earlier
notes said the locals had to come ahead of the statement. That isn't so. In `CPhysical::ApplyCollision(CEntity *)`
(5435c0), `CShadows::StoreShadowForPedObject` (707b40) and `CGlass::FindWindowSectorList` (71afc0), three initialised
dummies after the last statement give the same numbers as three at the top. Those are first-pool `$T`s ($20 -> $23). In
5435c0 the dot product's temporaries are numbered after the else branch's locals, which come 20 lines below it.
`CEntity::PreRender` (535fa0) has late-pool numbers (522+), and it matches with 4, 7 or 12 extra locals. The hash only
keeps the number mod 4 or mod 8, so ONE LOCAL FEWER works as well as 7 more (or 3 more where the period is 4).

**Try:** first measure which deltas work with `int nDummyN = 0;` probes at the function's end, including the negative
ones read modulo the period. Then look for a named local anywhere in the function whose removal leaves the code as it
is, as well as for locals to add. In 535fa0, folding Android's `RpGeometry *pGeom = RpAtomicGetGeometry(pAtomic);` into
the test and the call (a member read, so the code doesn't change) matches with no unused locals. It still differs from
Android, so it keeps the tag. In 707b40, dropping `bIsPlayer` turns the x term round, but the original stores
`bIsPlayer` (`sete cl; mov [esp+0Ch], cl`), so removing it is wrong there. An `int`-returning getter (`GetType()` in
`switch (GetType())`) moved nothing in 535fa0.
