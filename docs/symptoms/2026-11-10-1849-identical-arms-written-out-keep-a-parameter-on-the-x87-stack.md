# Two identical if-arms written out keep a float parameter on the x87 stack

Folded into docs/decompiling.md#floats on 2026-11-15.

Family: floats

**Symptom:** the original keeps a float parameter on the x87 stack for most of the function (`fld [param]; fcom [0.0]`
at its first test, never popped, reloaded with `fld [param]` after a call), and ours tests it with `fcomp` and reads it
from its slot everywhere. Seen in `CVehicle::ProcessBikeWheel` (6d73b0, #22), for `fDriveDeceleration`, whose `else if`
chain the original compiles as one `friction / mass` with a conditional `* 0.2f`.

**Try:** Android's chain with the two arms that give the same value written out separately:

```cpp
else if (pHandling->fMass < 500.0f)
    fDriveDeceleration = mod_HandlingManager.m_fWheelFriction * 0.2f / pHandling->fMass;
else if (GetModelIndex() == 441)
    fDriveDeceleration = mod_HandlingManager.m_fWheelFriction * 0.2f / pHandling->fMass;
else
    fDriveDeceleration = mod_HandlingManager.m_fWheelFriction / pHandling->fMass;
```

cl merges them itself into the original's `fld friction; fdiv mass` before the tests and one `fmul 0.2`, and keeps the
parameter on the x87 stack: the function went from 1473 bytes off to 14. Writing the merged form by hand
(`(mass < 500.0f || model == 441)`, or `decel = friction / mass; if (...) decel *= 0.2f;`) kept it in memory, and so did
every other change tried; an extra arm assigning it a constant (`= 0.0f`) also put it on the stack, but that arm isn't
in the original.
