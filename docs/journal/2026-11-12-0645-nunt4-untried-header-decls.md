# Untried copies, round 4: header declarations and the emitters' own order (nunt4)

**Done:** applied #1933's finding (explicit inline constructors and destructors go into a file's run of copies, generated
ones where first used) to the untried slots of chunks with no open claim and no open PR on the unit (#1910, #1890 and
#1865 were open). Most units with untried runs had claims and releases in the last six hours, all released; I took those
where every recent claim was released. 165 functions match:

- Declarations as Android has them: Game.cpp's `ReloadIPLs`/`GenerateTempPedAtStartOfNetworkGame` (by Android's file
  order) and `CPedAttractor::ms_tasks` as the real `std::vector`, which brings out its `allocator`/`_Destroy_range`/
  `_Tidy`/`clear` copies (7, 53c4d0-53c890); `CCustomBuildingDNPipeline` and `CCustomBuildingRenderer` constructors and
  destructors defined in their .cpp files (4); `SetupExceptionHandler` (Debug.cpp); `~CAEAmbienceTrackManager` with the
  global defined; GetIsUpgrade returning the bit (tag.cpp's copy).
- Global arrays defined where Android defines them bring out their classes' generated constructors (symptom 0643):
  CExplosion, CScriptRoadBlock, CRegisteredPointLight, CRope, and Shadows.cpp/specialfx.cpp's ten already emitted.
- Main.cpp reading the far clip, fog start and search-light counts through Android's getters: 10 copies (53d4d0-53d5a0).
- Copies the emitting objects already had, named by aligning the object's order with the slots (symptom 0644):
  EventHandler.cpp 61, AEPedSpeechAudioEntity.cpp 26, setpieces.cpp 10, script9.cpp 6, streaming.cpp 5 (four empty
  functions already in the source), and a dozen single ones.

**Learned:**
- `TimeCycle.h`'s `SetFogRed/Green/Blue` (Android's, three declarations) flip `CCam::Process_DW_CamManCam` (51b120, 109
  bytes) at any extra count from 0 to +8 (it matched again at +16), so they stay out and Main.cpp keeps its direct stores;
  53d550-53d570 are their copies. `GetFarClip`/`GetFogStart` alone flip `LoadHandlingData` (5bd830) 4 bytes: Init_overlay's
  #1600 pad 1 -> 4 fixes it (ReadIniFile still matches).
- Game.h's two declarations flip ConstructStatLine and AllocateDefaultTasks: Stats.cpp's #1259 pad 2 -> 10, PedGroup.cpp's
  #1602 pad 61 -> 59.
- The original interleaves Game.cpp's `std::vector` template copies with its own functions (three before TidyUpMemory, two
  after it), where ours writes them all just before `CPedAttractor::Shutdown`; the bare `ret`s 53c4f0/53c530 stay
  unnamed (one is `_Destroy`, the other unknown). Game.cpp's `_Ptr_cat` copy (53c4e0) can't be accepted while
  PedAttractor.cpp's is (`multiple definition`).

**Decided:** left `4d6c70` (`CAEAmbienceTrackManager`'s constructor: defining the global constant-folds it away),
`4b84e0`/`4b84f0`/`4b8560`-`4b8600`/`4b8af0`-`4b8b40` (EventHandler.cpp's object doesn't emit those getters, and its
PedIntelligence group is in another order than ours), `720f90` (probably `CLightFx`'s constructor, which needs Android's
`CLightFx` class and array), `62f160` (EventHandler.cpp, earlier, also defines `GetTaskSecondary`), the fluff.cpp pairs and
anything under a unit an open PR touches (ModelInfo.cpp's CStore copies, ColModel.cpp's run, PedAttractor.cpp's
`std::vector` copies, Ped.cpp's).

**Next:** the remaining EventHandler.cpp and Events.cpp gaps by writing their getters' callers as Android does; the
CStore copies (4c5ce0-4c5fc0, 20 slots, unique by the aligner) and PedAttractor's eight once #1910 has landed; Shadows.cpp's
`706c20`-`706c50`; `CLightFx` for specialfx.cpp.
