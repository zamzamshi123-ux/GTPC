# 2026-12-04: a gang war's end leaves the player's gang its blips (GTA_FIXES, from SilentPatch, sp2, #5007)

**Done.** SilentPatch's "gang wars no longer remove map blips of the player's gang" (SilentPatch for GTA
SA, MIT, by Silent, used with his permission), rewritten as plain source under `GTA_FIXES` in
`CGangWars::ReleasePedsInAttackWave` (gangwars.cpp).

**Cause, in our source.** When a gang war ends, `ReleasePedsInAttackWave(bKillAllBlips = true, ...)` walks the ped pool
and, besides the attack wave's own peds, clears the radar blip of every ped with `bClearRadarBlipOnDeath` set. Peds
recruited into the player's group have that flag too (their blip goes with them when they die), so the player's
homies lost their blips. The original's test is the `test ah, 0x20` at 445db1, which SilentPatch extends with an
`IsInPlayersGroup` call.

**The change.** Under `#if defined(GTA_FIXES)`: the kill-all-blips test also needs `!CPedGroups::IsInPlayersGroup(pPed)`.

**Checked** by reading only: the loop and the original's bytes at 445da3-445df6. A gang war's end wasn't played.

**Next.** #5007's list.
