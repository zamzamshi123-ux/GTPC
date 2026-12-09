# 2026-11-09: AddScriptEffectSystem and AddScriptSearchLight as equivalent (#69)

**Done:** `CTheScripts::AddScriptEffectSystem` (492f90) and `AddScriptSearchLight` (493000) are recorded with
`--equivalent`: one differs only in its loop padding, the other only in a `cmp` encoding (`38 d8` for cl's `3a c3`), both
in functions the crack moved (config/rewritten.csv). Source unchanged but for leaving `NONMATCHING`.

**Left:** `ProcessCommands1400To1499` and the inline copies 492c80-492f80, as before.
