# 2026-11-09: AddToBuildingSwapArray and AddScriptSphere as equivalent (#66)

**Done:** `CTheScripts::AddToBuildingSwapArray` (481140) and `AddScriptSphere` (483b30) are recorded with `--equivalent`.
Only their loop padding differs, in functions the crack moved (config/rewritten.csv). Source unchanged but for leaving
`NONMATCHING`.

**Left:** script5.cpp's inline copies `sub_485860` to `sub_4859b0`, as before.
