# CColStore::Shutdown matches as it was written

4114d0 (`freeCollisionFilePool` in config/functions.csv, `_ZN9CColStore8ShutdownEv` by its label) had a draft in
ColStore.cpp, never recorded, whose comment said it was 0xa3 bytes against 0xb0. Compiled now, with no change, it
matches: something in the headers since (most likely CPool's inline `GetSlot` and destructor) has caught up with it.
The `#ifdef` and the stale comment are gone and it's accepted.

That suggested a sweep: every recorded draft in Game compiled with `/DNONMATCHING` through `try-func.py --flags`, which
records nothing, to find others that have come to match.
