# ColStore's unrecorded drafts

**Done:** five of #5's functions that sat in `#ifdef NONMATCHING` without being recorded: `EnsureCollisionIsInMemory`,
`HasCollisionLoaded`, `LoadAllCollision` and `SetIfCollisionIsRequiredReducedBB` (`sub_410470`) match, and
`SetCollisionRequired` (`sub_4104e0`), which the crack moved, is recorded as equivalent.

**Learned:**

- `EnsureCollisionIsInMemory` takes the current area when there's no player, then compares, where Android only tests
  the player's area.
- `LoadAllCollision` requests the models with no flags. Its SIB byte was gone once the rest of the file had matched.
- `SetCollisionRequired`'s only difference was the CVector2D's `mov [esp], ecx` and `lea eax, [esp]`, which cl writes with
  a zero displacement and the crack's reassembly without.
- The loop form and the condition form are in symptoms/2026-11-09-2112.

**Next:** in this file, `Shutdown`, `AddColSlot` and `GetBoundingBox` are still in `#ifdef NONMATCHING`, and
`LoadCollision` needs `CMissionCleanup`.
