# 2026-11-06: CAEWaterCannonAudioEntity from source

**Done:** all seven functions of `Game/Audio/AEWaterCannonAudioEntity.cpp` match. `AESoundManager.h`, `AEAudioEntity.h` and
`AEBasicDefinitions.h` come over from Android as they are, and every `CAESound` offset the chunk reaches agrees with this
binary (`m_EmittedVolume` +0x14, `m_RollOffFactor` +0x18, `m_RelativeFrequency` +0x1C, `m_Environment` +0x56, 0x74 bytes in all).
`AEAudioHardware.h` is partial, and `Renderer/watercannon.h` is Android's.

**Learned:** the sounds' settings are data in this build ([symptom](../decompiling.md#globals-and-constants-data)).
`bSquirt` starts `false` and is set in an `if`, as the original clears its stack slot before the first return. `SetRollOffFactor`
goes ahead of `SetEmittedVolume` here: the only order of the three setters that matches.
