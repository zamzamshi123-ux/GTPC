# 2026-11-08: CAEVehicleAudioEntity's per-vehicle processing

**Done:** a third part of #137, built on #990 and #1014: all 29 functions from `ProcessDummyStateTransition` (`004FCA10`)
to `Service` (`00502280`) are in `src/Game/Audio/AEVehicleAudioEntity.cpp`, 26 matching and 3 drafts (`ProcessDummyJet`,
`ProcessPlayerJet` and `ProcessAIHeli`, 6, 14 and 26 bytes of scheduling). `sub_4ff900` is Android's `ProcessGenericJet`:
both jets call it with that signature, and it sits after `ProcessDummySeaPlane` as in Android's file. The label of
`PlayHornOrSiren` (`CVehicleAudioEntity__ProcessHorn`) is now its Itanium name, as the name check refused it.
`cVehicleParams` has Android's constructor and `CAutoPilot` its `RecordingNumber` (as in `a1-48-record`).

**Learned:** the statics of the rest of the file follow Android's order too, with three surprises: Android's literal 0.67 is
`AE_AIRCRAFT_FRONT_TO_REAR_LEAKAGE`, its "unused" `AE_DUMMY_APACHE_VOLUME` is 6.0 and used by `ProcessAIHeli`, and the
RC car volume table, which needs two statics, is set at startup (`sub_84d190`) and sits after all the file's other
initialised data. `CancelVehicleEngineSound` is inlined with a constant sound by `ProcessDummyStateTransition` and
`ProcessDummyGolfCart`, so the draft stays compiled outside its `#ifdef`. The PC's hovercraft and train brakes read
uninitialised locals (Gas, Brake, FreqAdd), where Android starts them at 0. Two symptom files: factoring of float sums
and parenthesised products moving the x87 scheduling.

**Decided:** three no-op statements are a FAKEMATCH (#1058): duplicated `if`/`else` arms in `ProcessSpecialVehicle`, an
empty `AE_BMX` arm in `JustGotOutOfVehicleAsDriver` and a redundant `return` in `ProcessDummyStateTransition`.

**Next:** the three drafts, `ProcessPlayerVehicleEngine`, `AddAudioEvent(int, float)` and the Vorbis/WMA functions at the
end of the chunk, which belong to other source files (`CAEVorbisDecoder`, `CAEWMADecoder`).
