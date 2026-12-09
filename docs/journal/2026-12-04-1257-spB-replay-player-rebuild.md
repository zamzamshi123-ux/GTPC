# 2026-12-04: a replay of CJ in other clothes or with another body type no longer crashes (GTA_FIXES, from SilentPatch, spB, #5007)

**Done.** SilentPatch's "PlayerPed replay crashes" fix (SilentPatch for GTA SA, MIT, by Silent, used with his
permission), rewritten as plain source under `GTA_FIXES` in `CReplay::DealWithNewPedPacket` and
`CReplay::FinishPlayback` (replay.cpp). SilentPatch hooks the `RestoreStuffFromMem` call at 45f060 and the
`RebuildPlayer` call at 45cf87, both 1.0 US addresses in our build's own functions.

**Cause, in our source.** Two bugs, both from the replay's CJ being a second `CPlayerPed`:

- *Other clothes, then a cutscene.* `DealWithNewPedPacket` makes the replay's CJ, gives him the clothes the replay
  recorded (`RestorePlayerClothes`) and calls `CClothes::RebuildPlayer(pPed, true)`. That builds the player model, which
  every player ped shares (`ConstructPedModel` swaps the model info's clump), from the replay's clothes and body, and
  sets `gOldClothesState`, the clothes builder's record of its last build, to them. When the replay ends,
  `FinishPlayback`'s `RestoreStuffFromMem` deletes the replay's peds and puts the real CJ back in the world, but nothing
  rebuilds him: the shared model and the record stay the replay's while CJ's `CPedClothesDesc` is his own, and the
  next cutscene crashed (SilentPatch's report).
- *Another body type.* The replay sets the ped's `m_motionAnimGroup` to the recorded one (`ANIM_PLAYER_FAT_PED`,
  `ANIM_PLAYER_MUSCLE_PED` or the normal one), and `RestorePedAnimations` blends any animation up to `ANIM_STD_IDLE`
  from that group with no test that it's loaded. `RebuildPlayer`'s `RequestMotionGroupAnims` streams in only the group
  `GetPlayerMotionGroupToLoad` picks from today's fat and muscle stats, so a replay recorded with another body type
  blends animations that aren't loaded.

**The change.** Under `#if defined(GTA_FIXES)`, as SilentPatch has it:

- after the replay CJ's `RebuildPlayer`, both the "fat" and the "muscular" animation blocks are requested
  (`STRFLAG_DONTDELETE | STRFLAG_PRIORITY_LOAD`, `RequestMotionGroupAnims`' flags) and loaded;
- after `RestoreStuffFromMem`, `CClothes::RebuildPlayer(FindPlayerPed(), false)` rebuilds the real CJ from his own
  clothes and today's stats. Its `RequestMotionGroupAnims` marks the block he doesn't use as deletable again, so the
  extra blocks don't stay.

The matching builds don't define `GTA_FIXES`: same bytes.

**Next.** #5007's list.
