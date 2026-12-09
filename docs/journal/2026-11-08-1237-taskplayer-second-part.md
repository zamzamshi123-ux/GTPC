# TaskPlayer.cpp, second part (#264)

**Done:** `PlayerControlDucked`, `PlayerControlZelda`, `CTaskSimpleSwim::ProcessSwimmingResistance` and
`ProcessEffects` match. `PlayerControlFighter`, `ProcessSwimAnims` and `ProcessControlInput` are new drafts.
`PlayerControlZeldaWeapon`'s draft now reads `bFirstPerson` through `GetFirstPerson()`, which fixed that half of it.
`ProcessPlayerWeapon` (6.4 KB) wasn't started.

**Learned:**
- PC's swim and on-foot code differ from Android's in many small ways: no `m_nLastParticleTime` (effects every frame),
  `m_bUseMouse3rdPerson` where Android tests for a keyboard, fire to dive and only from idle or breast stroke, no
  division of the extracted velocity by the time step, and a water resistance `pow(0.9, timestep)` blend of the old and
  new speed. Several of Android's literals are PC tweak constants (`SWIM_TORSO_PITCH_RATE` for `-0.08f`,
  `SWIM_PITCHROLL_SCALE_MAX` as a divisor).
- `CTaskComplexJump` is 0x14 bytes. `ANIM_STD_WEAPON_FWD` is 50 and `ANIM_STD_IDLE_SWIM` 14.
- The weapon-info flags read with `shr` go through `bool` getters, as `GetAimWithArm` does: `GetHeavy` and
  `GetFirstPerson` were added for bits 9 and 2.
- The swim tweak floats are `static const float`s in `.rdata` 87087c..8708e8, in Android's DWARF order, with one PC-only
  value (0.9, the resistance base) left as `unk_8708d0`.

**Next:** `ProcessPlayerWeapon`; Fighter's lock-on forward dot product (the term order); the drafts' notes say what
differs in each.
