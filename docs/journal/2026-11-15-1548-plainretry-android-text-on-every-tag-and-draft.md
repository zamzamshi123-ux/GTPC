# 2026-11-15: Android's plain text retried on every game FAKEMATCH tag and draft (plainretry)

**Done**: after #2653 closed #2437 by retrying Android's text, an automated pass tried every `FAKEMATCH (#` tag in
src/Game (180) and every game draft (65) in Android's form, on main 2c201caab: for each, PC's signature with Android's
body, and for a tag inside a function only Android's lines where they differ around the tag (its comment and the
statement after it). Each variant went into a copy of its unit in the same folder (`<stem>.rt_<id>.cpp`) and try-func
compared the one function; 362 runs, 12 at a time, about 15 minutes. 247 still differ, 113 don't compile (Android-only
names), and two tags now match with Android's text:

- `CTrain::ProcessControl` (6f86a0, #2503): `float WheelHeight = -...m_vecMin.z;` on one line, as Android has it. line-diff
  pairs it with libGTASA's line 1284 with no hunk (the two-line form had a shift).
- `CPedAcquaintanceScanner::IsScanPermitted` (603a30, #2515's head tag): `bool bIsPermitted = true;` at the declaration,
  which the DWARF's location list backs (constant 1 from the IsAlive call on). The arms' own `= true` stay (#2629 found
  libGTASA's rows have them). #2515's tail tag stays.

**Learned**: try-func runs in a private folder per process, so copies of one unit under other names can be compared at
the same time in one worktree. Header changes since these tags were written removed both gaps, as with #2437. The full
log (site, form, bytes off) is in the agents' nearmiss/plain-retry.txt; nearest misses are 6a8580 (#1075, 1 byte) and
4c4f70 (#628, 3 bytes).

**Next**: re-run the same pass after the next batch of header changes.
