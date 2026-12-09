# 2026-11-09: The route pools' operator deletes as equivalent (#20)

**Done:** `CPointRoute::operator delete` (41b7d0), `CPatrolRoute::operator delete` (41b820) and `CNodeRoute::operator
delete` (`NodeRoutePool__release`, 41b870) are recorded with `--equivalent`. They were drafts one byte off, the flag
read's `lea` having its base and index the other way round, and the crack moved all three (config/rewritten.csv), so
that byte isn't cl's to give.

**Decided:** drafts whose only difference is a crack form, in functions config/rewritten.csv lists, are worth sweeping for:
several chunks still hold them as drafts from before `--equivalent` existed.
