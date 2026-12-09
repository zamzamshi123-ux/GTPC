# 2026-11-07: AEPedSpeechAudioEntity's conversation drafts

**Done:** two of #125's leftovers are drafts now, `RequestPedConversation` (`sub_4e50e0`) and `SetUpConversation`
(`sub_4e3a00`), in `src/Game/Audio/AEPedSpeechAudioEntity.cpp`.

**Learned:**

- PC's `RequestPedConversation` returns false while a ped conversation is happening, with nothing else in that test:
  Android's block there (the arm-only shape of #891) isn't in this build. The two distance tests copy the difference
  into `RelativePosition` before `MagnitudeSqr` (the frame is 0x18 with it, 0xc without). What's left is the order of
  the two `GetAllocatedVoice` calls: the original calls pPed1's first, and cl calls pPed2's first with either operand
  order, through a pointer local, with `!=` or with int casts.
- `SetUpConversation` differs throughout: the original pops `GetRandomNumberInRange`'s arguments right after each call
  where cl defers them, and keeps the greetings' contexts in the other registers. An if/else or an inverted ternary
  gives the same code as Android's.

**Decided:** both stay drafts. Both `AddSayEvent`s, `GetSoundAndBankIDs` and `IsGlobalContextImportantForStreaming`
are still free; `GetCurrentCJMood`, both `PlayLoadedSound`s and `GetSpeechContextVolumeOffset` are #1009's.

**Next:** the call order in `RequestPedConversation`.
