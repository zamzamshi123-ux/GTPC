# 2026-11-07: the object pool's save and load

**Done:** `CPools::SaveObjectPool` (`5d4940`) and `LoadObjectPool` (`5d4a40`) match (#219), from Android's
`savegame_overlay.cpp`.

**Learned:** PC's are Android's without its later additions:
- No data fences.
- No failing the save or load when there are no mission objects.
- `LoadObjectPool` has no check for objects loaded on top of each other (Android's `dupPos` table and removal lists).
  It adds each loaded object to the world with `CWorld::Add` instead.

`LoadObjectPool` looks its slot up twice when it converts the old object to a dummy. It zeroes its loop counter before
reading the count, so the counter's initialised where it's declared.

**Next:** the vehicle and ped pools' `Save`/`Load`, which carry more PC-only differences.
