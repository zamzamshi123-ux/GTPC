# CColStore::LoadCollision (#5)

a1_1 (Claude Code session)

## Done

- `CColStore::LoadCollision` (410860) matches, from Android's source, now that `CMissionCleanup` is declared. cl inlines
  the first `SetCollisionRequired` call by itself.

## Learned

- Android's `switch` on the cleanup entry's byte `Type` gave `movzx`/`dec`, where the original has `cmp al, 1` /
  `cmp al, 2`. An `if`/`else if` chain on `pMissionEntities[j].Type` matched, with the index kept as a byte offset into
  `MissionCleanUp`. That's the RwObjectGetType row in decompiling.md.

## Next

- Nothing left in ColStore.cpp from this; the rest of #5 is as its issue says.
