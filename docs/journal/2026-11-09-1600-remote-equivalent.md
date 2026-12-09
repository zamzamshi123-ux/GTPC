# 2026-11-09: CRemote::TakeRemoteControlledCarFromPlayer as equivalent (#49)

**Done:** `TakeRemoteControlledCarFromPlayer` (45ae80) is recorded with `--equivalent`. Its one differing byte, the base
and index of the inlined `CPool::GetIndex`'s flag read, is in a function the crack moved (config/rewritten.csv). Source
unchanged but for leaving `NONMATCHING`.

**Left:** the next file's inlines at 45af40-45af90, as before.
