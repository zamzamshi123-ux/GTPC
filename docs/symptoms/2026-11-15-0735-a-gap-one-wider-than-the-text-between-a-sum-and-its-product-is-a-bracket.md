# A gap one column wider than the text between a sum and its product is a bracket round the product, and cl 13 can need it

Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.

Family: order

**Symptom:** a matched float statement `C + x * k` (or ours `x * k + C`) whose libGTASA row puts the `+` and the `*`
one column further apart than the text between them: `CAEVehicleAudioEntity::ProcessVehicleSkidding`'s
`AE_CAR_SKID_BIKE_BASE_FREQ + (fMaxRatio * ...)` (`+` at 44, `*` at 57: 13 = `+ (fMaxRatio *`, 12 without the
bracket), ProcessPlayerTrainBrakes' `AE_TRAIN_BRAKE_MIN_FREQUENCY + (fRatio * ...)` (gap 10), ProcessDummyTrainEngine's
`fMinEngineFrequency + (fRatio * fEngineFrequencyRange)` (10), ProcessBoatEngine's `-3.0f + (fScaledEngineSpeed * 3.0f)`
(22), GetFreqForPlayerEngineSound's `AE_PLAYER_OFF_BASE_FREQ + (AE_PLAYER_OFF_FREQ_RANGE * vp.fSpeedRatio)` (28), and
`Frequency *= (AE_DAMAGED_HELI_FREQ + GetRandomNumberInRange(...))` in the three heli functions (`*=` at 13, `+` at 38).
ProcessEngineDamage's four sums have the exact gap (9 = `+ fRatio *`) and no bracket.

**Try:** write the bracket where the gap has it. Every one above matches with it, and for two of them the bracket is
what cl 13 needs: ProcessDummyGolfCart's `AE_GOLFCART_MIN_FREQ + fRatio * AE_GOLFCART_FREQ_RANGE` is 8 bytes off and
ProcessDummyTrainEngine's `fMinEngineFrequency + fRatio * fEngineFrequencyRange` 9 bytes off, while both match with
`(fRatio * ...)` (the #1706 family: a redundant bracket changes cl 13's x87 order). Where the bracket is free, the
gap alone decides it.

Two more forms the columns chose that compile identically: `a = a * b[i] * k` and `a *= b[i] * k`
(`CAEWeaponAudioEntity::PlayGunSounds`, `*=` at 34, the inner `*` at 97), and a constant-first sum with a converted
or call operand. One sum was NOT free: `CAECollisionAudioEntity::PlayLoopingCollisionSound`'s
`m_pAudioEventVolumes[...] + 20.0f * CMaths::Log10(MIN(...))` is 241 bytes off against our
`CMaths::Log10(...) * 20.0f + m_pAudioEventVolumes[...]`, though UpdateLoopingCollisionSound's identical sum is free in
either order (its volume is read before the MIN branch), so try-func every swap.
