# 2026-12-04: extra6 can be picked, and asked-for extras don't carry over (GTA_FIXES, from SilentPatch, spE, #5007)

**Done.** SilentPatch's "allowed extra6 parts to be picked when a random extra is to be picked" and "fixed a glitch
allowing bikes without engines to spawn" (its reset of the requested extras, which also fixes lightless taxis)
(SilentPatch for GTA SA, MIT, by Silent, used with his permission), rewritten as plain source under `GTA_FIXES` in
VehicleModelInfo.cpp.

**Cause, in our source.**
- A model's component rule `COMPRULE_ANY` (4) picks `CGeneral::GetRandomNumberInRange(0, COMPRULE_ANY_NUM_EXTRAS)`.
  The int `GetRandomNumberInRange` is `(int32)(num * (max - min)) + min` with `num` under 1, so with 5 that's 0 to 4:
  the sixth extra (`extra6`, index 5) is never picked.
- `CVehicleModelInfo::SetComponentsToUse` (a stored car being brought back, `COMMAND_SET_CAR_MODEL_COMPONENTS`) asks
  the next vehicle made for two extras, through `ms_compsToUse`. `ChooseComponent` and `ChooseSecondComponent` take
  the request and put it back to -2, but `CreateInstance` calls them only for a model with extras. A model with none
  leaves the request for the next vehicle that has some, which then gets the extras asked for another model, often
  -1, none: taxis without their roof light, bikes without the engine their extras carry.

**The change.** Under `#if defined(GTA_FIXES)`: `COMPRULE_ANY` picks from 0 to `NUM_VEHICLE_EXTRAS` (6), so all six
extras can come up (a model with fewer gets none for a missing one, as PC's `CreateInstance` already tests); and
`CreateInstance`'s branch for a model without extras puts `ms_compsToUse` back to -2 as well as `ms_compsUsed` to -1,
as SilentPatch does.

**Checked:** `build.py --nonmatching --fixes` compiles and links it; the matching gates are unchanged. Not tried in
game.

**Next.** #5007's list.
