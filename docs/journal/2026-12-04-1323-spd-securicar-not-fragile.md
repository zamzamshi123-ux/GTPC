# 2026-12-04: Securicars aren't fragile against the player (GTA_FIXES, from SilentPatch, spD, #5007)

**Done.** SilentPatch's "revert leftover GTA III code making Securicars very fragile against the player" (SilentPatch
for GTA SA, MIT, by Silent, used with his permission), rewritten as plain source under `GTA_FIXES` in
`CAutomobile::VehicleDamage` (Automobile.cpp). SilentPatch turns the `jne` at 0x6A806F (in 0x6A7650), the model test
`m_nModelIndex == MODEL_SECURICA` (0x1AC), into a `jmp`, so the block after it never runs.

**Cause, in our source.** After `VehicleDamage` has worked out the health a collision takes off (`fImpulse`, past the
threshold and times the handling's collision damage multiplier), a Securicar's is multiplied by 7 when the damage
entity's status is `STATUS_PLAYER`, which is the player's car. SilentPatch calls it a GTA III leftover; in San Andreas
it makes a Securicar the player rams lose health seven times as fast as any other car.

**The change.** Under `#if defined(GTA_FIXES)` the Securicar block is left out (it's the `#else`), as SilentPatch's jump
does. The RC vehicles' and the Rhino's multipliers after it are unchanged.

**Checked.** The gates (matching build unchanged); `build.py --nonmatching --fixes` compiles the fix with cl 13.
