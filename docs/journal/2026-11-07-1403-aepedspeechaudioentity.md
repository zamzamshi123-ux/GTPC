# 2026-11-07: AEPedSpeechAudioEntity

**Done:** #125, from Android's `Code/Audio/AEPedSpeechAudioEntity.cpp`, its data (`AEPedSpeechAudioEntityData.inl`) and
its speech enum and table headers (`Code/Audio/PC/`), in `src/Game/Audio/AEPedSpeechAudioEntity.cpp`. 59 of the chunk's
69 functions match. The header has Android's classes, which land exactly on this build's 0x100 bytes after
CAEAudioEntity's 0x7c. Other headers got what the file uses: the speech ped types, CGameLogic's game states, the float
stats, the ped frame ids, CTheScripts::LastMissionPassedTime, CPedModelInfo's audio accessors, CPedIntelligence's
facial task and partial CTaskSimpleFacial/CTaskComplexFacial.

**Learned:**

- The placeholders are Android's functions, but not in Android's order:
  - `sub_4e3710` Service, `sub_4e37f0` ReservePedConversationSpeechSlots, `sub_4e3870` ReservePlayerConversationSpeechSlot,
    `sub_4e38c0` RequestPlayerConversation, `sub_4e3960` ReleasePlayerConversation, `sub_4e52a0` ReleasePedConversation
  - `dummy_4E3F50` GetPedTalking, `sub_4e3fb0` StopCurrentSpeech
  - `CPedSound__InitModelSound` GetVoiceAndTypeForSpecialPed, `sub_4E4200` GetSexFromModel, `sub_4E4260`
    GetSexForSpecialPed, `sub_4e4400` GetSoundAndBankIDsForScriptedSpeech, `sub_4E58C0` GetVoiceAndTypeFromModel
  - `sub_4e4600` IsGlobalContextImportantForInterupting, `sub_4E46F0` IsGlobalContextUberImportant
  - `sub_4e4950` CanWePlayScriptedSpeech, `sub_4E49B0` GetNumSlotsPlayingContext
  - `ZN23CAEPedSpeechAudioEntity28CanWePlayGlobalSpeechContextEs` at `4e49e0` is GetNextPlayTime, and `sub_4e5f10` is
    CanWePlayGlobalSpeechContext
  - `sub_4e4e80` the pedless StopCurrentSpeech, `dummy_4E69E0` CanPedHoldConversation
- PC's code tests ranges against the enums' ends where Android tests the last value (`m_PedType >= PED_TYPE_END`, a
  pain context `> PAIN_START && < PAIN_END`), and compares in other orders in a few places. CanPedSayGlobalContext lists
  PED_TYPE_GIRLFRIEND as its own case returning false. GetVoice returns -1 from each case.
- PC's gen speech table (`gGenSpeechLookup`, `8af8a8`) has 6 at context 20, voice 106, second entry, where Android's
  has 255; everything else in the five tables is the same.
- The player's speech boost in AddScriptSayEvent is a global float holding 3.0f (`unk_8c80e8`) where Android has the
  constant.
- Android's FAKEMATCH in the pedless Initialise (a 5-byte copy for five flags, for arm) isn't needed here: five
  `= false` statements match.

**Decided:** left for now, still in asm and compiled but not recorded: AddSayEvent (both), PlayLoadedSound (both),
GetSoundAndBankIDs, GetCurrentCJMood, GetSpeechContextVolumeOffset (which reads a float table at `8c8120` where Android
has a switch), SetUpConversation, RequestPedConversation and IsGlobalContextImportantForStreaming (its jump table
matches, but cl puts the false block before the true one, whatever the source order).

**Next:** those ten.
