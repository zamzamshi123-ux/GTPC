# 2026-11-07: CAEVehicleAudioEntity's helpers

**Done:** the first 50 functions of #137, `004F4D10` to `004F63E0`: 49 match and `CancelVehicleEngineSound` is a draft.
They're the bank slot functions, the static ones, the inhibit timers, `GetAccelAndBrake`, the dummy engine volume and
frequency curves, `JustGotInVehicleAsDriver`, the radio switches, the player engine volume, the skid values, the horn and
siren state, the six empty `ProcessPlayer*` functions, `CAETwinLoopSoundEntity`'s inline constructor and the class's own.
`AEVehicleAudioEntity.h` now has Android's whole class at its PC offsets (0x24c bytes, settings at 0x80, `m_SkidSound` at
0x184), with `tVehicleAudioSettings`, `cVehicleParams` and the engine sound enums; `AEBasicDefinitions.h` has Android's
`AE_VAT_*` enum.

**Learned:** the PC file is Android's in another order, with the leaf functions first, so most placeholders take Android's
names from that order and their callers. Android's 231-row settings table has the PC table's bytes exactly, as do its
`HornPattern` and the five curve tables. The PC has its own tuning values (`fSkiddingFactor` 1.0 against 0.75, a fixed 0.75
in the code, `bDriveSkidOn` true), and works the ranges out at startup (`sub_84ce30` on), which the build now sets aside, so
they're defined with their real initialisers. The new header names moved `AEPoliceScannerAudioEntity.cpp`'s symbol numbers,
so `PlayLoadedDialogue` stopped matching (`docs/decompiling.md`, the 64-slot finding): with this header, 58 to 15 (mod 64)
`struct Dn;` lines match both functions there, so it has 5 now instead of 20. Flipping the `+` it differed in made no
difference, as the order follows symbol numbers, not the source. The four symptom files of this time have the rest.

**Decided:** `m_VehicleAudioSetting` replaces the three flat members main had for it, so `shopping.cpp`, `garages.cpp` and
`Vehicle.cpp` read `m_VehicleAudioEntity.m_VehicleAudioSetting.X` (same code). `s_pPlayerAttachedForRadio` keeps main's
`CVehicle *` type, which other files link to, though Android's is `CPlayerPed *`. `s_DummyEngineSlots` is only declared, as
the data check finds its slots at several offsets. `CancelVehicleEngineSound` is a draft after over 20 tries at one clamp.

**Next:** the rest of #137 from `AddAudioEvent` (`004F6420`) on. The draft's comment lists what was tried.
