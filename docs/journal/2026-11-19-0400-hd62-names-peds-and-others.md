# 2026-11-19: hd62, the last folders' and osw.cpp's IDA placeholders named (#3299)

**Done:** the 35 placeholders of src/Game/Peds, Task, ModelInfo, Weapons, Clothes, Collision, Animation,
EventHandler, IOP and Maths, and osw.cpp's 42, have names; the C-side names of their rows in `config/aliases/`,
`config/data/` and `config/matched/` follow.
- From libGTASA's DWARF (9), each a file-scope variable of the same file, matched by value and use:
  PedGeometryAnalyser's `ms_EntityIsTall` (6.0), PlayerPed's `playerIdlesAnimBlock` (the "playidles" block index the
  constructor stores), TaskCarAccessories' `PLANE_ROLLOUT_TIME` (0.15), TaskGoTo's `offsetFromDoorHinge`,
  `offsetBeforeOpen` and `offsetGoingIn` (0.75, -0.5, 2.0, CTaskComplexGotoDoorAndOpen's targets), WeaponInfo's
  `HEAD_RANGE_MULT` (0.04), CollisionPlugin's `gPluginOffset` (what RpClumpRegisterPlugin returns) and
  VehicleModelInfo's `initialised` (the bool the DWARF declares after pMatFxIdentityFrame, cleared by
  ShutdownEnvironmentMaps).
- TaskPlayer.cpp reads `CWeapon::ms_fExtinguisherAimAngle` through Weapon.h's declaration, as Camera.cpp does, in
  place of its `extern "C" float unk_8d610c`; its alias row is Camera.csv's.
- Invented, with `real name unknown` comments (25): Ped.cpp's PC-only tweaks (`bHalveShoulderRotation`,
  `fWindScale*`, `fWobbleAngleMult`), CPed's `IsPedStateFreeForAI`, PedIntelligence's two collision scanner
  constants, the trivial functions nothing calls (`CivilianPedReturnFalse`, `MatrixReturnThis`...),
  `nDriveByGunFlashDuration`, `fTargetRadiusCopy`, `fStandUpBlendDelta`, `SWIM_WATER_RESISTANCE_BASE`,
  `AreMaterialsEqual`, `AddVehicleRemapTxd`, CClothesBuilder's `RequestTexture` and eecdstream's `GetLastInQueue`
  (after Android's GetFirstInQueue).
- osw.cpp (42, invented): the Windows layer's PC-only globals and functions (video memory, the multi-monitor flags,
  the user directories, the DirectShow player's interfaces, the CPU queries, the code checksum, the registry helpers,
  the key-message helpers nothing calls). deps/rw36 has the SDK's libraries and headers but not its skeleton
  sources, so nothing there names them.

**Left in #3299's list:** only comment mentions of addresses (the RenderWare files' and a few game files' notes on
asm labels such as im3dpipe.c's sub_80e990), which name nothing in code.
