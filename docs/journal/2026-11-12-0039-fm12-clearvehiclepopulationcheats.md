# 2026-11-12: ClearVehiclePopulationCheats calls the two cheats again (fm12)

**Done**
- #1517: cheat.h's `ClearVehiclePopulationCheats` calls `AllCarsAreShitCheat()` and `AllCarsAreGreatCheat()` as
  Android's does, where it had their inlined result (`= false`). Those two cheats call it back, so cl keeps their own
  calls of it out of line, as the original does, and both pass their constant directly again: the `thisCheat` locals and
  the tags went. Every function in cheat.cpp and the full build match.

**Learned**
- docs/symptoms/2026-11-12-0039: an inline in a call cycle with its caller isn't inlined there, so a body reduced to
  what the asm shows can lose the call that kept a caller's call out of line.

**Left**
- Nothing on #1517.
