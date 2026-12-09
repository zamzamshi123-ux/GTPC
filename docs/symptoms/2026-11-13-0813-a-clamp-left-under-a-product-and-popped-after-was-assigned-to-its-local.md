# A clamp left under a product and popped after the store was assigned to its local first

Folded into docs/decompiling.md#floats on 2026-11-14.

Family: floats

**Symptom:** after a MAX/MIN clamp the original loads the other factors, multiplies by `st(1)` and pops the clamped
value once the result is stored (`fld ts / fmul RATE / fmul st(1) / fadd [m] / fstp [m] / fstp st(0)`), where the
draft multiplies the clamped value in place (`fmul ts / fmul RATE / fadd [m] / fstp [m]`). Two bytes per site, and the
tail both branches share moves with it. `CTaskSimpleSwim::ProcessControlInput` (688a90), the underwater torso pitch.

**Try:** assign the clamp to the local it clamps, then use the local:

```cpp
fTorsoPitchAdd = MAX(-1.0f, MIN(1.0f, fTorsoPitchAdd));
m_fPitchTorso += CTimer::GetTimeStep() * SWIM_TORSO_PITCH_RATE * fTorsoPitchAdd;
```

for `m_fPitchTorso += ... * MAX(-1.0f, MIN(1.0f, fTorsoPitchAdd));`. A named local's value is a live range of its own
on the x87 stack, ended after the statement, where the bare `?:` is consumed by the product. (Android has
`CMaths::Max(CMaths::Min(...))` in one branch there: on PC those are real calls, so that isn't it.) In the same
function a compare `fld 0.0 / fcomp st(1)` for the draft's `fcom [0.0]` was the MAX's arguments the other way round,
`MAX(0.0f, x)`.
