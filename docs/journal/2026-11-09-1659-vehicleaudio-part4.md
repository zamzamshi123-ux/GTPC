# 2026-11-09: CAEVehicleAudioEntity part four (#137)

**Done:** `ProcessPlayerVehicleEngine` (`4fbb10`, 3840 bytes) and `AddAudioEvent(int, float)` (`4f6420`, 4448 bytes)
match from Android's code; three old drafts match now: `AddAudioEvent(int, CEntity *)` (`4f7580`),
`ProcessVehicleRoadNoise` (`4f8b00`) and `ProcessTrainTrackSound` (`4fa3f0`). `PlayHornOrSiren`'s draft is closer (the
fast siren's test). Still drafts: `CancelVehicleEngineSound`, `Initialise`, `PlayHornOrSiren`, `ProcessAIHeli`,
`ProcessPlayerJet`, `ProcessDummyJet`.

**Learned:** PC's player engine differs from Android's in four places: the full-throttle test is `ThisAccel > 150`
(`AE_FULL_ACCEL_MIN_THRESHOLD`, which Android has as `>= 151`), single-gear cars use `MIN(RealGear, 1)`, the cruise count's
speed test reads `AE_ACC_FOR_CRZ_COUNT` (0.05, a static Android lists as unused), and every state calls
`IsAccInhibitedForLowSpeed` once more. `AddAudioEvent`'s splash adds `AE_VOLUME_TWEAK` (the zero static Android folds).
Declaring `cTransmission::GetGearMaxVel` moved the fragile 4c27d4 again, so `m_GearRatio` is public instead. Splitting
an add into its own statement fixed two scheduling drafts; the `(float)` cast of #1103 fixed two more places (#1276).

**Decided:** the jets' and `ProcessAIHeli`'s scheduling (15 to 20 more variants each: casts, split statements, unused
locals, Android's own text, `/G6`/`/G7`) and `CancelVehicleEngineSound`'s clamp copy (about ten) stay drafts;
`Initialise`'s tail merges weren't retried. The Vorbis/WMA functions weren't touched: no unit for them exists yet and
Android has no Vorbis source.

**Next:** the Vorbis/WMA functions at `5023f0`..`502ee0` are filed under this unit but belong to `CAEVorbisDecoder`
and `CAEWMADecoder`'s own files; they want a `functions.csv` move first.
