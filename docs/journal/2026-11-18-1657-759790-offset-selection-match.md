# 2026-11-18: TriStripStripTris matches with VC6

**Done:** `TriStripStripTris` (`759790`, #346) matches the compact reference
using the repository's stock VC6 compiler and flags.

Selecting into `offset` and copying it to `bestOffset` at the join reduced
the draft's raw/masked instruction diff from 88/36 to 51/29. Using the
explicit `if`/`else` to set `currentAttempt` brought it to 6/4. Clearing
`bestSize` first and saving `trisUsedTemp`, `cacheOffset` and `bestOffset`
in that order produced 0/0. The accepted comparison confirmed the bytes and
relocations with the compact reference.

**Decided:** Keep the edge tests and trial loop intact. Mark the spelling of
the initial offset and trial setup as FAKEMATCH in #3265, since the byte
comparison cannot prove how the original source spelled the locals.
