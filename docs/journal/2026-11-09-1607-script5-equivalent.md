# 2026-11-09: CTheScripts::ReadMultiScriptFileOffsetsFromScript as equivalent (#58)

**Done:** `ReadMultiScriptFileOffsetsFromScript` (4867c0) is recorded with `--equivalent`. Only its loop padding differs
(three `nop`s for cl's `lea ecx, [ecx]`), in a function the crack moved (config/rewritten.csv). Source unchanged but for
leaving `NONMATCHING`.

**Left:** the rest of #58, as before.
