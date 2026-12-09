# A product chain keeps its order as one statement per factor, or fully parenthesised

Folded into docs/decompiling.md#floats on 2026-11-15.

Family: floats

**Symptom:** a chain of seven factors, two on the x87 stack and five in memory, where the original multiplies them in
the source's order (`fld fCheat; fmul [m_fEngineAcceleration]; fmulp st(2); fxch; fmul st(1); fmul [0.4]; fmul
[throttle]; fmul [timestep]`), and ours, from one expression, starts from a member and leaves the stack values for last.
Seen in `cTransmission::CalculateDriveAcceleration` (6d05e0, #282):

```cpp
fAcceleration = fCheat * m_fEngineAcceleration * fScale * fMult * 0.4f * fThrottleSetting * CTimer::GetTimeStep();
```

Every order of the factors, a local for the first four, and a split after the 0.4f or after the throttle stayed
reordered.

**Try:** one compound statement per factor, into the static the result goes to:

```cpp
fAcceleration = fCheat * m_fEngineAcceleration;
fAcceleration *= fScale;
fAcceleration *= fMult;
fAcceleration *= 0.4f;
fAcceleration *= fThrottleSetting;
fAcceleration *= CTimer::GetTimeStep();
```

gave the original's instructions, with no store until the last. So did the expression with every step parenthesised,
`((((fCheat * m_fEngineAcceleration) * fScale) * fMult) * 0.4f) * fThrottleSetting * CTimer::GetTimeStep()`, though
it parses the same: cl keeps explicit parentheses as written here. Compare `2026-11-09-0039`, where parentheses didn't
help and locals per group did.
