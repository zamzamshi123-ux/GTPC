# A conditional doubling is an else-if arm with `* 2.0f`

Folded into docs/decompiling.md#floats on 2026-11-15.

Family: floats

**Symptom:** the original loads `CTimer::ms_fTimeStep` before a test and multiplies it by a constant in each arm, and one
arm then has `test al, 2` / `je` around a lone `fadd st(0), st(0)` before the shared `fsubr [member]; fstp [member]`.
Ours, with the doubling in a local (`fSub = ts * C; if (cheats) fSub *= 2.0f; x -= fSub;`), has `fld st(0); faddp st(1)`
and keeps the result on the stack with `fst` where the original stores it and loads it again for the next test. Seen in
`CBmx::ProcessAI` (6c1470, #275), the AI's pedalling decay, where a bike on car cheats loses it twice as fast.

**Try:** an `else if` chain with each arm written out, the doubled one as a `* 2.0f` after the constant:

```cpp
if (m_fControlPedaling > 5.0f)
    m_fControlPedaling -= CTimer::GetTimeStep() * BMX_SPRINT_AI_SPRINTINGSUB;
else if (m_nVehicleFlags.bUseCarCheats)
    m_fControlPedaling -= CTimer::GetTimeStep() * BMX_SPRINT_AI_RECOVERINGSUB * 2.0f;
else
    m_fControlPedaling -= CTimer::GetTimeStep() * BMX_SPRINT_AI_RECOVERINGSUB;
```

cl merges the last two arms into one `fmul` and a conditional `fadd st(0), st(0)`, hoists the `fld` of the time step
above the first test, and shares the subtract and store: that matched. It's the same family as
[identical arms written out](2026-11-10-1849-identical-arms-written-out-keep-a-parameter-on-the-x87-stack.md).
