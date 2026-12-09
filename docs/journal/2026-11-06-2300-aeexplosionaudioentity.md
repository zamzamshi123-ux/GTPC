# 2026-11-06: AEExplosionAudioEntity

**Done:** `UpdateParameters` and `AddAudioEvent` (`sub_4dcbe0`) match.

**Learned:** `AddAudioEvent` tests the bank the other way round from Android, with the load first. `sub_4dcf20`, listed in this
chunk, is `CAEFireAudioEntity::Initialise`, and went with #84.

**Decided:** three stay in asm. The constructor and destructor at 5074b0 and 506b90 are inlines, called only from the static
initialiser and `atexit` thunk of an object defined elsewhere, and the destructor is really `~CAEAudioEntity`, with the
base's vtable. `sub_4DCF10` has no references and nothing to say whose it is.

`AEAudioEnvironment.h` has Android's whole class in this and in #504, as both add the file.

**Next:** the rest of `AEAudioEnvironment.cpp` (#112) once #504 is in.
