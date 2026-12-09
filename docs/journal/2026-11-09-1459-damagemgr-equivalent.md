# 2026-11-09: CDamageManager::GetDoorStatus as equivalent (#272)

**Done:** `CDamageManager::GetDoorStatus` (6c2230) is recorded with `--equivalent`. Its one differing byte, the base and
index of `[ecx + eax + 9]`, is at 6c223d, inside the range the crack patched (6c223d-6c2242 in config/rewritten.csv).
Source unchanged but for its comment.

**Left:** the rest of #272, as before.
