# 2026-11-07: AEScriptAudioEntity.cpp

**Done:** 15 functions of #129, with `CAudioManager__isWavLoaded` from #128, which is `GetMissionAudioLoadingStatus`. Two
drafts: `ProcessMissionAudioEvent`, and `PlayLoadedMissionAudio`, which matches byte for byte.

**Learned:** the label on 0x4EBF60 doesn't name what's there, so `try-func.py` refuses any call to it from a function with the
right name, and `PlayLoadedMissionAudio` can't be accepted until `config/functions.csv` says otherwise. PC's mission audio passes
`Event` where Android has each case's constant, and keeps `fEventVolume` and the old volume in locals in `UpdateParameters`, where
Android's expressions read the sound again.

**Decided:** the draft of `ProcessMissionAudioEvent` was left after its size came down from 0x246c to 0x1aa8 bytes, against the
original's 0x1c50. 72 hunks are left, mostly tails merged here and not there. `CAEScriptAudioEntity`'s constructor and destructor stay
in asm until `CAudioEngine`'s, their only callers, are compiled. What's at 0x4EE9A0, 0x4EE9E0, 0x4EE9F0 and 0x506C20 to 0x506C40 isn't
this class's, as far as the asm shows, so it was left.

**Next:** go through the hunks of `ProcessMissionAudioEvent` with an alignment of the two listings.
