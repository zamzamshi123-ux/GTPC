# An `||` early return moves which arm keeps a shared tail

Folded into docs/decompiling.md#the-block-layout on 2026-11-15.

Family: flow

**Symptom:** two arms end with the same statements (here `SetEnvironment(4); SetRollOffFactor(2.5f); SetDoppler(...);
m_HornSoundPtr = AESoundManager.RequestNewSound(&ScratchSound);`), and cl merges them as the original does, but keeps the
shared copy in the other arm: the original keeps it in the first arm and the second jumps back into it, where cl keeps
it in the second and the first jumps forward. Everything else is the same code, a few blocks moved.
`CAEVehicleAudioEntity::PlayHornOrSiren` (4f99d0) was 17 instructions off that way after the parentheses searches,
setter orders, nested and merged ifs, the horn test before the bell's and the bank tests turned round.

**Try:** look for an early `return` with an `||` test in the arm that keeps the copy, and give each operand its own `if`
and `return`. `if (HornType <= 0 || HornType > 9) return;` became

```cpp
if (m_VehicleAudioSetting.HornType <= 0)
    return;
if (m_VehicleAudioSetting.HornType > 9)
    return;
```

and the function matched (both forms test and jump the same way; only the tail's place changes). gp3b's `gen.py`
pointed at it: its `noret` generator, dropping that `return` (which changes what the code means), took the function from
16 to 5 instructions, so the test's shape was what decided it.
