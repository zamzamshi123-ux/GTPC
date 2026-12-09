# VC6: choosing into the trial offset changes the live ranges

Family: locals

**Symptom:** In `TriStripStripTris` (`759790`), several mutually exclusive branches
pick the first edge offset. With each branch storing into `bestOffset`, the draft
compiled 88 raw / 36 masked instructions away from the reference.

**Try:** Store the identical constants into the existing `offset`, then save
`bestOffset = offset` at the join. This gave 51 / 29 with the same compiler and
flags. Adding the explicit pass-top `if`/`else` for `currentAttempt` gave
6 / 4. This was measurable with `rank-drafts.py 759790 --show 5` before
accepting the function. The final accepted version also clears `bestSize`
first and saves `trisUsedTemp`, `cacheOffset`, and `bestOffset` in that order.
