# 2026-11-19: hd61, `.bss` of nine game files in the original's order (#2746)

**Done:**
- hd57's one-or-two-out files:
  - **glass.cpp**: the six `TempBuffer*Stored*` counters in Android's order (ours had them reversed);
  - **garages.cpp**: `pOldToGarageWeAreIn` in Android's place, after `LastGaragePlayerWasIn`, and a placeholder
    defined first for 96c028-96c02b, the 4 bytes nothing refers to between `NumGarages` and the header constants
    (`garagesUnreferencedWord`, our name);
  - **Radar.cpp**: `MapLegendCounter` ahead of `gRadarTextures`, and the `gTransform*` statics ahead of
    `airstrip_blip`;
  - **Coronas.cpp**: `NumCoronas` ... `gpCoronaTexture` the other way round from Android's text, which the original
    has in its definition order (c3e000-c3e03b).
- Defined where only a header declared them, from Android's text:
  - **cargen.cpp**: `CTheCarGenerators`' five statics (c279d0-c2b950; cargen.h's `GetCarGenerator` and
    `AddSpecialPlate` read `CarGeneratorArray` and `m_SpecialPlateHandler` first, which gives the original's order),
    `Camera.h` included first for the header constants;
  - **PlantSurfPropMgr.cpp**: `CPlantSurfPropMgr`'s three (c38070-c39ed8), whose comment said
    PC_PlantsMgr_overlay.cpp defined them; nothing did;
  - **TaskAttack.cpp**: `CTaskSimpleFight::m_aComboData`, `m_aHitOffset` and `m_sStrikeSpheres` (c170d0-c178d8).
- **Main.cpp's `TimeStartedCountingForFade`** is GenericGameStorage.cpp's, as in Android's text: the original has it
  at c16ee0, after `StillToFadeOut`, in that file's `.bss`. Main.cpp declares it `extern`, and both files' aliases
  send it to `unk_c16ee0`. Main.cpp's section then has nothing of another file's.
- `data-rows.py bss` placed what this gives (see the pull request).

**Not done, and why:**
- streaming.cpp, AnimManager.cpp, ColStore.cpp and Clock.cpp (`ms_nLastClockTick`, `ms_nMillisecondsPerGameMinute`):
  a header's inline touches the static before any of the `.cpp`'s definitions, so it comes out last whatever they
  are. For AnimManager.cpp the original's order needs `ms_numAnimations` and `ms_numAnimBlocks` touched before
  `GetNumAnimAssocDefinitions`' body, which nothing in the `.cpp` can do: only taking the body out of AnimManager.h
  for that one unit, which is a header change in every unit that reads it.
- GenericGameStorage.cpp: the original's section (c15f60-c16f18) doesn't follow Android's definitions reversed, and
  its labels give sizes Android's don't (`ms_LoadFileName` 0x68 after `ms_LoadFileNameWithPath`, 260 bytes in
  Android; `ms_ValidSaveName` 0x100), so its declarations need working out first.
- IKChain.cpp and TempColModels.cpp: see 2026-11-19-0130.
