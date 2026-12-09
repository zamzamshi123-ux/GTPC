# CAEScriptAudioEntity's constructor (#129)

**Done:** `CAEScriptAudioEntity::CAEScriptAudioEntity` (`5074d0`), the copy AudioEngine.cpp already emits, accepted from
there. Android's inline body in AEScriptAudioEntity.h stores the members in another order: PC's sets
`m_nLastMiniGameLoopTriggerTimeMs`, `m_nMeshGateTriggerCount` and `m_bMiniGameOneShotTriggered` first and `m_bInACrane`
on its own after `m_pCrane`, so the inline now does that (Android's `m_bMiniGameOneShotTriggered = m_bInACrane = false`
is split). No other function changed: the build and `try-func.py --all` stayed clean.

**Learned:** `--accept` re-sorted AudioEngine.csv's labels and matched rows; nothing was dropped.

**Left:** the rest of #129, as before.
