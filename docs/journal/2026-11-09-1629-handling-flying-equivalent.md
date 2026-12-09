# 2026-11-09: cHandlingDataMgr::GetFlyingPointer as equivalent (#290)

**Done:** `GetFlyingPointer` (6f52d0) is recorded with `--equivalent`. Its one differing byte, the register order of
`lea [ecx + eax + 7b24h]`, is inside the range the crack patched (6f52e2-6f52e9 in config/rewritten.csv). Source unchanged
but for leaving `NONMATCHING`.

**Left:** `FindExactWord` (a register choice, not the crack's) and the rest of #290, as before.
