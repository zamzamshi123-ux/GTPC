# 2026-11-06: AEFireAudioEntity

**Done:** `Initialise`, `Terminate`, `UpdateParameters`, `PlayFireSounds`, `PlayWaterSounds` and `AddAudioEvent` match.

**Learned:** Android's `switch` in `UpdateParameters` is a chain of comparisons here, in the order 1, 2, 4, 3, as four
consecutive cases give a jump table under `cl`. The second sound's volume is `fEventVolume - 17.0f`, and its client variable
`fEventVolume + 3.0f`, where Android has the sums split up. `sub_4dcf20`, listed under `#119`, is `Initialise`: `FxSystem_c::Init` calls it.

**Decided:** three stay in asm. `CAEFireAudioEntity`'s constructor is an inline nothing in this file uses, so it wouldn't be
emitted here. `sub_4DD420` and `sub_4DD430` have no references and nothing to say whose they are.

**Next:** `AEExplosionAudioEntity.cpp` (#119).
