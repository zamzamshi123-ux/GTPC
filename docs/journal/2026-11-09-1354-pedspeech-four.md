# 2026-11-09: four of AEPedSpeechAudioEntity.cpp (#125)

**Done:** the source already had all four, unrecorded. `IsGlobalContextImportantForStreaming` (4e4510) matches with
the two ped-type tests as separate `if`s (with `||` the `return true` block comes out after the `return false`).
`CAEPedlessSpeechAudioEntity::AddSayEvent` (4e60d0) matches once it tests `b_Initialised` and the entity apart, has
the same streaming test as the ped one (`IsGlobalContextImportantForStreaming`, else `IsVeryBusy`), and assigns its
vector after declaring it. `GetSoundAndBankIDs` (4e5920) matches with a range test on `m_PedType` before
`GetSpecificSpeechContext`, and `m_SoundID` first in the phrase-memory test. `CAEPedSpeechAudioEntity::AddSayEvent`
(4e6550) is a draft: PC's 3.0f is the global `unk_8c80e8`, the interrupt test is written out with the current
context in a local, and only the prologue's shrink-wrapping differs.

**Learned:** `docs/symptoms/2026-11-09-1354-a-declared-then-assigned-vector-keeps-its-temporary.md`. The count of
requested models is tested as `> 15` and the free slot as `>= 5` on PC.

**Left:** the `AddSayEvent` draft.
