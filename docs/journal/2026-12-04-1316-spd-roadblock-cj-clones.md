# 2026-12-04: no CJ clones at gang roadblocks in a zone with no gang (GTA_FIXES, from SilentPatch, spD, #5007)

**Done.** SilentPatch's "fix CJ clones spawning in gang roadblocks in neutral zones" (SilentPatch for GTA SA, MIT, by
Silent, used with his permission), rewritten as plain source under `GTA_FIXES` in
`CRoadBlocks::GenerateRoadBlockPedsForCar` (roadblocks.cpp). SilentPatch patches 0x4613C2 there (0x461170): the test
`modelId != -1` after the gang loop becomes `modelId > 0`. #5007's list had it under `GenerateRoadBlocks`.

**Cause, in our source.** `CCarCtrl` makes a roadblock's peds when the player comes near a car flagged
`bCreateRoadBlockPeds`: cops for a law enforcement vehicle, otherwise `PEDTYPE_GANG1`. For gang peds,
`GenerateRoadBlockPedsForCar` takes a model from the first gang with a strength in the current zone
(`CGangs::ChooseGangPedModel`), and gives up only when that returns -1. `modelId` starts at 0, so in a zone where no
gang has a strength it stays 0, the peds.ide `null` model that is CJ's, and the roadblock is manned by `CCivilianPed`s
with CJ's model, as in "End of the Line"'s roadblocks.

**The change.** Under `#if defined(GTA_FIXES)`: the function gives up (makes no peds) for any model at or below 0, as
SilentPatch's `jg` does. With a gang in the zone nothing changes.

**Checked.** The gates (matching build unchanged); `build.py --nonmatching --fixes` compiles the fix with cl 13.
