# 2026-11-19: hd62, Control's and FrontEnd's IDA placeholders named (#3299)

**Done:** the 99 placeholders defined in src/Game/Control and src/Game/FrontEnd have names (with their calls in
ControllerConfig.cpp and osw.cpp); the C-side names of their rows in `config/aliases/`, `config/data/` and
`config/matched/` follow. All are invented, each with a `real name unknown` comment: Android's replay.cpp is empty
and libGTASA's DWARF has no CReplay, no CPacketVehicleUpdate and none of these globals, so nothing names them.
- replay.cpp/replay.h (82): the globals StoreStuffInMem keeps (`Stored*`, named after what they hold), the playback
  camera's (`PlaybackCamMode`, `PlaybackCamX`..., `PlaybackCamTargetX`...), the look-around camera's
  (`LookAroundCam*`), FinishPlayback's (`bLoadSceneAfterPlayback`, `LoadSceneX`...), the bytes nothing refers to
  (`nUnused*`, `aUnused*`), the packet functions (`StorePedAnimations`, `StorePedUpdatePacket`,
  CPacketVehicleUpdate's `Fill` and the `FillCar`/`ExtractCar`... pairs, by RecordThisFrame's dispatch), the pool
  conversions' getters and `SetUpReplayCamera`. They stay globals and free functions: nothing shows they were
  CReplay's.
- The trivial functions nothing calls (`ScriptReturnZero`, `EmptyTagFunction`...), hud.cpp's
  `SetHelpMessageWithNumber` (after CHud::SetHelpMessage) and the stat update's `fStatValue`/`nStatMaxValue`,
  CMenuManager's `DisplayNoCDScreen` and `IsField5cSet`, and Frontend_PC.cpp's `SETTINGS_FILE_VERSION`.

**Learned:** invented names of functions with external linkage must be unique across the game: two files'
`CustomPipeInstanceD3D9CB` linked as a multiple definition in #3348's first build, which `try-func.py --all` didn't
catch. Trivial free functions get their file in the name (`ScriptReturnZero`, `EmptyTagFunction`).
