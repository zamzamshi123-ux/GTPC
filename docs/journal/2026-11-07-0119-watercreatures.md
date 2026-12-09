# WaterCreature_c and WaterCreatureManager_c's smaller functions

#286, in part. Eleven functions match, in `src/Game/Vehicles/WaterCreatures.cpp`: the constructors and destructors, `Exit`,
the manager's `Init` and `Exit`, `GetRandomWaterCreatureId`, `TryToFreeUpWaterCreatures`, `CanAddWaterCreatureAtPos` and
`TryToExitGroup`.

`WaterCreature_c::Init`, `WaterCreature_c::Update` and `WaterCreatureManager_c::Update` are still asm, not attempted: each needs
more of `CPlaceable`, `CWorld` and `CWaterLevel` declared. `g_waterCreatureMan` and `ms_waterCreatureInfos` stay declared only.

The rest of the chunk from `sub_6E51F0` on doesn't look like this class: they're small accessors on a 14-byte vertex and
`CWaterManager__AddWaterPolyToZone`, which go with `WaterLevel.cpp`. Nothing says which class, so they stay in asm.
