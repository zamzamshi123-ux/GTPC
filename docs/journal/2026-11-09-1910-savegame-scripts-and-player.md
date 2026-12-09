# CTheScripts and CPlayerPed Save and Load (#219)

a1_1 note: four more functions in `savegame_overlay.cpp`, from Android's source. This branch builds on #1325.

## Done

- `CPlayerPed::Save` (5d57e0) and `Load` (5d46e0) match. `CPlayerPedDataSaveStructure` is declared in
  `SaveStructures.h` with its PC layout (0x84 bytes, no wanted multiplier). Its Construct and Extract are inline
  there, as PC has no copy of either.
- `CTheScripts::Save` (5d4c40) and `Load` (5d4fd0) match.
  - PC's are Android's without the data fences, mission scripts and their area, streamed scripts, script resources
    and odd-job state. Load also doesn't clear the two script globals Android does.
  - The global variables go in 51200-byte pieces.
  - Load finds the invisible entities again (building, object or dummy) and clears their `bIsVisible` and
    `bUsesCollision`, where Android drops them.

## Learned

- `CPlayerPed::Save` takes its size store before the structure's constructor only with the initialiser on the
  declaration, as with `LoadVehiclePool`'s counter.
- A pointer-or-zero ternary that branches puts its true arm first (`docs/symptoms`).

## Next

- What's left of #219 is the task copies from 5f65a0 on and the small `sub_` functions, none of them mine.
