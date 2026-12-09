# 2026-11-07: CAEPedSpeechAudioEntity's leftovers

**Done:** `GetSpeechContextVolumeOffset` (`4e4ae0`, #125) matches. `GetCurrentCJMood` (`4e53b0`), both
`PlayLoadedSound`s (`4e5cd0`, `4e6380`) are now drafts, much closer than SalihOPP's starting points. The pedless one is
7 bytes off.

**Learned:** PC reads many of this file's constants from data where Android has literals:
- The volume offsets come from a table at `8c8120`: the CJ strains' quiet ends (-18, -21), then the stomach rumble,
  drowning and breathing (-6, 3, -12). The strains rise to floats at `b61c14`/`b61c18`, which nothing writes, so they're
  0 as on Android. The case bodies are in that order too: strain, exhale, rumble, drowning, breathing.
- CJ's mood thresholds are at `8c80f8`-`8c8104` (650, 10000, 600, 200).
- The speech volumes and roll-offs are at `8c80ec`-`8c80f4` (3, 3, 2), and the pedless ones at `8c8134`/`8c8138`
  (3.5, 12).

Other differences:
- `GetCurrentCJMood` clears `bGangBanging` before counting the group, and checks Ryder, Sweet, then Smoke.
- Both `PlayLoadedSound`s pass the entity's position by reference, and their missing-entity paths come last
  (`if (entity) { ... }`).
- The pedless one builds a real `vFront` and sets the environment before the roll-off.
- The ped one tests `BREATHING` before `STOMACH_RUMBLE`.

**Didn't work:**
- `IsGlobalContextImportantForStreaming`: cl puts the false block first whether `default` comes first, last, or is
  missing, and with a `break` to a final `return true`.
- The pedless `PlayLoadedSound`'s last 7 bytes: putting the roll-off in a local, making it `const`, or using either
  setter order didn't change it.

**Next:** the rest of #125: both `AddSayEvent`s, `GetSoundAndBankIDs`, `SetUpConversation` (`sub_4e3a00`) and
`RequestPedConversation` (`sub_4e50e0`).
