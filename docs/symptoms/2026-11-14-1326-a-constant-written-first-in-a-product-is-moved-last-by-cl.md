# A constant written first in a product is moved last by cl

Folded into docs/decompiling.md#floats on 2026-11-15.

Family: floats

**Symptom:** libGTASA's rows for `CTaskSimpleFight::FightHitCar` (61d0b0, #2055), TaskAttack.cpp:1164 and 1168, have
the inner multiply (the mass by the constant) at the first `*` and the outer one at the second, with the mass loads at
45 and 56 at two tabs: the columns of `.00075f * pHitCar->pHandling->fMass * fStrikeDamage` and `.01f * ...`, the
constant written first and without its leading zero (`0.00075f` puts every column one further on). Android's
`fStrikeDamage * (fMass * 0.00075f)` isn't the original's. PC's code multiplies the mass by fStrikeDamage and then by
the constant: cl moves the constant to the end of the chain, so the original's order and `fStrikeDamage * fMass * k`
give the same instructions, and both still load fStrikeDamage first unless the mass is bracketed.

**Try:** read a product's columns before reordering it to suit cl: the original's text can put a constant first that
cl's code shows last. In FightHitCar, `.00075f * (pHitCar->pHandling->fMass) * fStrikeDamage` matches; the bracket is
still the #2055 workaround.
