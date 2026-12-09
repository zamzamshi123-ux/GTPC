# 2026-11-18: fm-2864, PlaneSectorStreamRead's version helper becomes a flag

**Done.** `PlaneSectorStreamRead` (763310) no longer needs the invented `VersionBad` helper. What VC6 needs is the
subtree arms' `||` in value context, so a local `RwBool badVersion = (version < BASE) || (version > CURRENT);` tested
with `if (badVersion)` gives the same bytes. The helper is gone and the FAKEMATCH (#2864) tag sits on the flag. The
empty then-arm in the left world arm is unchanged and still tagged.

**Variants** (all on top of the matching file, measured with `try-func.py --symbol _PlaneSectorStreamRead --diff`):

| Form | Result |
| --- | --- |
| `||` written in each arm (baseline) | 298 bytes differ, 0x2b6 vs 0x2a0 |
| local flag set to the `||`, then `if (flag)` | matches |
| `if ((... || ...) != FALSE)` | matches |
| flag built in two statements (`flag = a; flag = flag || b;`) | matches |
| `else if (... || ...)` after the FindChunk test | 298 bytes differ |
| the flag (or `!= FALSE`) in the first version check too | 536 bytes differ |
| left world arm: `if (planeSector->leftSubTree == NULL) goto fail;` | 297 bytes differ, 0x28a |
| left world arm: `if ((... == NULL) != FALSE) goto fail;` | 297 bytes differ |
| left world arm: the plain test, with the flag form in the arms | 297 bytes differ |
| left world arm: the flag set to `leftSubTree == NULL`, then tested | 297 bytes differ |

So a value-context `||` works whatever the spelling, but the first version check has to stay a plain `||` test,
which is why the flag stays tagged: the original's four arms were written differently from its first check, and
there's no evidence of how. The left world arm's merge with the left plane arm's tail isn't touched by any value
form.

**Not done:** the empty then-arm. RW precedent for the flag: Android's rphanim.cpp sets
`needToStream = (...) || (...);`, though not as an if's only use.
