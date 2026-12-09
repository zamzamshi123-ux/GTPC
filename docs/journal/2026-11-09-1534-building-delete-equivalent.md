# 2026-11-09: CBuilding::operator delete as equivalent (#3)

**Done:** `CBuilding::operator delete` (4040a0) is recorded with `--equivalent`. Its one differing byte, the base and
index of the `lea` of `m_aFlags[index]` in the inlined `CPool::Delete`, is in a function the crack moved (config/rewritten.csv).
Source unchanged but for its comment.

**Learned:** compiling every draft file with `NONMATCHING` defined (through a wrapper that defines it and includes the
file) and running `--equivalent` on each draft the crack touched finds the drafts that are equivalent as they stand: 67
of 183 were.

**Left:** the rest of #3, as before.
