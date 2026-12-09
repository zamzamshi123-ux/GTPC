# 2026-11-09: CWorld::ProcessVerticalLine as equivalent (#174)

**Done:** `ProcessVerticalLine` (5674e0) is recorded with `--equivalent`. Its draft comment already said the only
difference is the scan-code test the crack rewrote (`nop` and an 8-byte `cmp word ptr [...], -1` for cl's 9-byte form), and
config/rewritten.csv lists the function as moved. It was already compiled in the matching build; only its comment changes.

**Left:** the rest of #174, including zsrv's claim on 565300, as before.
