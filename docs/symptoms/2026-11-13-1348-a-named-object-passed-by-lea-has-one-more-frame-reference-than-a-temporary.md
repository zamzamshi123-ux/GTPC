# A named object passed with `lea` has one more frame reference than a temporary

Folded into docs/decompiling.md#constants-and-data on 2026-11-14.

Family: classes

**Symptom:** the original constructs a class object (a `CMatrix` from an `RwMatrix *`), then passes it to an operator
with a fresh `lea ecx, [esp+N]` and destroys it right after, where Android's temporary (`MatLTM = CMatrix(m, false);`,
`vecResult = CMatrix(m, false) * In;`) passes the constructor's returned `eax` instead. In the frame log the temporary
`$T` has `refs=2` (constructor and destructor) and a named object `refs=3` (constructor, operator, destructor); the slot,
the live set and every other variable are the same (`CSpecialFX::AddWeaponStreak` 7233f0, `IsOnScreen` 6e67a0).

**Try:** count the original's `lea`s of the slot: three means a named object, and its destructor right after the
operator means a block of its own (`{ CMatrix matrix(m, false); MatLTM = matrix; }`). That's the original's shape, not a
workaround (#908, #942).
