# 2026-11-07: CCamera's scripted commands and three more

**Done:** seven more of `Game/Core/Camera.cpp`'s functions (#26), from Android's source:
- `ProcessScriptedCommands`.
- The three `float` overloads it reaches: `ProcessVectorTrackLinear(float)` (`sub_50d350`), `ProcessVectorMoveLinear(float)`
  (`sub_50d430`) and `ProcessFOVLerp(float)`.
- `Find3rdPersonQuickAimPitch`, `TakeControlNoEntity` and `ConsiderPedAsDucking`.

One FAKEMATCH (#1022).

**Learned:**

- `ProcessScriptedCommands` keeps `this` in `edx` across its three calls (`mov edx, ecx`, then `mov ecx, edx` before each).
  With the three wrappers and their `float` overloads compiled above it in the same file, `cl` does the same: it knows they
  leave `edx` alone. The overloads have to come first, as the wrappers call them.
- `m_f3rdPersonCHairMultY` is a static here (`unk_b6ec10`), where Android's is a member.
- `x * PI / 180.0f` folds into one multiply by PI / 180, which is what the overloads' `(270.0f - t * 180.0f) * PI / 180.0f`
  needs, but `FOV * 0.5f * PI / 180.0f` folds the 0.5 in too, where the original multiplies twice. Parenthesising the half
  FOV gave the original's bytes (FAKEMATCH #1022).

**Next:** what's left of #26 is listed on the issue.
