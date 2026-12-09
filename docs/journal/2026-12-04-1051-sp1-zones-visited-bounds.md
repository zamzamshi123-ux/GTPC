# 2026-12-04: going off the map no longer writes outside the visited-areas grid (GTA_FIXES, from SilentPatch, sp1, #5007)

**Done.** The first of the SilentPatch fixes on #5007's list (SilentPatch for GTA SA, MIT, by Silent, used with his
permission): its "territories fix", rewritten as plain source under `GTA_FIXES` in
`CTheZones::GetCurrentZoneLockedOrUnlocked` (zones.cpp).

**Cause, in our source.** `CTheZones::ZonesVisited` is a 10x10 grid of 600-unit squares from -3000 to 3000 (the map
screen's fog). `GetCurrentZoneLockedOrUnlocked` and `SetCurrentZoneAsUnlocked` index it by `(UInt8)((x + 3000) / 600)`
and `9 - (UInt8)((y + 3000) / 600)` with no bounds test. A plane or a boat takes the player past 3000 (index 10), or
past -3600 (a negative index, which the byte cast makes 255 and down). `SetCurrentZoneAsUnlocked` asks whether the
square is visited and, when not, writes it: outside the grid, into `ZonesRevealed` and the zone and zone info arrays
that follow (the extra gang territories, the Taxi Driver count that players report), or, for y from 3000 on, into the
wrong square. The radar's blips and the map screen's area name read the same squares.

**The change.** Under `#if defined(GTA_FIXES)`: the square's column and row are tested against the grid first, and a
position off it (or not a number) counts as visited, as SilentPatch has it, so `SetCurrentZoneAsUnlocked` writes
nothing there. On the grid nothing changes.

**Checked** headless (Linux port, i386, scratch probe on `scene-hook.patch`, not committed): the frame after the
scene's ready point the probe clears the grid, puts CJ at a point, calls `SetCurrentZoneAsUnlocked` and compares the
grid and the 2.5 KB after it (the reach of a byte index), then puts everything back.

| point | PC | fixed |
| --- | --- | --- |
| 0, 0 and 2999, -2999 | one square, `ZonesRevealed` +1 | the same |
| 3300, 0 | a byte written into `ZonesRevealed` itself (+65537) | nothing written |
| 0, 3300 | the wrong square (row -1) | nothing written |
| -3700, 0; -9000, -9000; 20000, 100 | a byte written past the grid | nothing written |
| 0, -3700 | written some 200 bytes before the grid (outside what the probe compares), `ZonesRevealed` +1 | nothing written |

**Next.** #5007's list.
