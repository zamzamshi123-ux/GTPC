# 2026-11-06: AEFrontendAudioEntity

**Done:** `Reset`, `IsLoadingTuneActive`, `IsRadioTuneSoundActive` and `UpdateParameters` match.

**Learned:** the falling bullet pass sounds are `1.0f - 2.0f * ProportionThrough`, with a positive proportion, where Android divides by
-350. `Reset` clears the bullet count before the retune sound.

**Decided:** `AddAudioEvent`, at 6400 bytes, wasn't attempted. The constructor and destructor are inlines emitted where
the object is defined. `sub_4DEF60` and `sub_4DEF70` have fields that aren't this class's, so they're left.

**Next:** `AddAudioEvent`.
