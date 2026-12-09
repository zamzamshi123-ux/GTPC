# 2026-11-07: CAEVehicleAudioEntity's sounds

**Done:** a second part of #137, built on #990: 31 of the 32 functions from `AddAudioEvent` (`004F6420`) to `Terminate`
(`004FB8C0`) are in `src/Game/Audio/AEVehicleAudioEntity.cpp`, 26 matching and 5 drafts (`AddAudioEvent(int, CEntity *)`,
`Initialise`, `ProcessVehicleRoadNoise`, `PlayHornOrSiren`, `ProcessTrainTrackSound`, each 3 to a few dozen bytes off with
the difference in its comment). `AddAudioEvent(int, float)` (4.4 KB) wasn't started. The file is in address order, and its
new placeholders take Android's names from their callers: `RequestNewPlayerCarEngineSound`, `StartVehicleEngineSound`,
`GetFreqForPlayerEngineSound`, `PlayRoadNoiseSound`, `PlayFlatTyreSound`, `PlayAircraftSound`, `GetAircraftNearPosition`,
`PlayBicycleSound`, `PlayHornOrSiren` and `UpdateBoatSound`. The header has Android's whole method list and its inline
destructor; `Transmission.h` gets Android's two gear accessors.

**Learned:** the PC's code is Android's with a different hand in many places: early returns where Android nests, clamps
written as `if (x > 1.0f) x = 1.0f;`, two-statement `MAX(0.0, MIN(...))` forms, and tuning values Android writes as
literals (the drowning factors, the RC volumes and angle, the dummy-vehicle volume cut) read from the file's statics. Every
static of the file is in Android's list in the same order, so the PC `.data` and `.bss` give each one its name; the
computed ones (`*_RANGE`, `*_INCREMENT`) are the `.bss` ones the static initialisers at `84cd70` on fill in. Three symptom
files (early returns and -1 in a register, a parenthesised product, clamping a local) and one extended
(`jnp` after `test ah, 41h`).

**Decided:** the destructor at `006D0A10` and the stubs `sub_6D0A80` to `dummy_6D0AF0` stay in asm: they sit right before
`Vehicle.cpp`'s first function (`6d0b10`), so they're that file's out-of-line inline copies, and the destructor can only be
compiled from a file that destroys a `CAEVehicleAudioEntity` (`CVehicle`'s constructor or destructor), none of which is
matched yet. `ProcessVehicleFlatTyre` has a FAKEMATCH (#1011) for a doubled `Volume = -100.0f`.

**Next:** `AddAudioEvent(int, float)`, the five drafts, and the rest of #137 from `ProcessPlayerVehicleEngine` on.
