# 2026-12-04: the second player's radar arrow at their own position (GTA_FIXES, from SilentPatch, sp3, #5007)

**Done.** SilentPatch's "second player's blip now displays in the correct position on the map" (SilentPatch for GTA
SA, MIT, by Silent, used with his permission), rewritten as plain source under `GTA_FIXES` in `CRadar::DrawBlips`
(Radar.cpp) and `FindPlayerCentreOfWorld` (player.cpp). The other half of #5007's line, gang wars clearing the
player's gang's blips, was sp2's #5067.

**Cause, in our source.** Two mistakes, both in the original's bytes:
- `CRadar::DrawBlips` draws an arrow for each of the two players, but takes the position from
  `FindPlayerCentreOfWorldForMap(0)` for both (`push 0` at 588581): in two player mode both arrows sat on the first
  player. SilentPatch pushes the loop's player instead.
- `FindPlayerCentreOfWorld(Player)` asks for `FindPlayerVehicle()`, the player in focus's vehicle, not `Player`'s
  (the inlined copies read `CWorld::Players[PlayerInFocus]`, at 56e2a4 and 56e2cb), so with the first player in a car
  the second player's centre was the first player's car. SilentPatch indexes them by `Player`.

**The change.** Under `#if defined(GTA_FIXES)`: `FindPlayerCentreOfWorldForMap(Player)` in `DrawBlips`, and
`FindPlayerVehicle(Player)` in `FindPlayerCentreOfWorld`. With one player (or `Player` the one in focus) nothing
changes.

**Checked** with a headless probe (the Linux port with the side-by-side scene hook, built with `GTASA_FIXES` on and
off): a second player made with `CPlayerPed::SetupPlayerPed(1)`, on foot at 2470 -1650, the first player in a car at
2495 -1680: `FindPlayerCentreOfWorld(1)` is 2495 -1680 (the first player's car) without the fix, 2470 -1650 with it.
The radar's arrows themselves weren't drawn.

**Next.** #5007's list.
