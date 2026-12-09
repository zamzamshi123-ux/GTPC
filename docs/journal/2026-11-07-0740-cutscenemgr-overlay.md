# 2026-11-07: CutsceneMgr_overlay.cpp from source

#106. All 28 of the chunk's own functions still in asm match (`RemoveEverythingBecauseCutsceneDoesntFitInMemory` and
`LoadEverythingBecauseCutsceneDeletedAllOfIt` were already matched in `CutsceneMgr.cpp` by #509), plus 12 inline copies
filed under `credits_overlay.cpp`.

**Done**

- `src/Game/Animation/CutsceneMgr_overlay.cpp`, in Android's `CutsceneMgr_overlay.cpp` order, with `CutsceneMgr.h` as `main`
  has it. The placeholders follow Android's file order and fit their bodies: `sub_5AFA90` is `GetNextLine` (inlined in
  `LoadCutsceneData_preload` too), `sub_5B0380` `AddCutsceneHead`, `sub_5b0390` `SetCutsceneAnim` (called by
  `LoadCutsceneData_loading`), `sub_5B0420` `SetCutsceneAnimToLoop`, `sub_5B0440` `SetHeadAnim`, `sub_5B0450`
  `AttachObjectToBone` (inlined in `LoadCutsceneData_loading`), `sub_5B04B0` `AttachObjectToParent` and
  `CCutscene__getCutSceneTimeInMS` `GetCutsceneTimeInMilleseconds`.
- `sub_5B1980`, `sub_5B1990` and `sub_5B19B0`, filed here, are `CutsceneObject.cpp`'s inline copies, and were accepted from it.
  `sub_5AF900`..`sub_5AFA40`, filed under `credits_overlay.cpp` (#160, which said they're this file's), are this file's, and
  were accepted from it.

**Learned**

- What PC does differently from Android: `LoadCutsceneData_postload` reads the animations straight from the image and closes
  the `.DAT` file; `DeleteCutsceneData_overlay` restores the player's weapons itself (with `LoadInitialVehicles`), from this
  unit's own copies of `bEverythingRemoved`, `gNumPlayerWeapons`, `gPlayerAmmo` and `gPlayerWeapons`, which nothing here sets;
  `LoadCutsceneData_overlay` only removes the zone's models when everything wasn't removed already; `Update_overlay` doesn't
  time the load; `CHud::SetHelpMessage` and `CMessages::AddMessageJumpQ` take PC's arguments; `AttachToFrame` clears
  `m_pObj` first; and the cutscene models' bounds are written `<= 319` (symptoms).
- `CCutsceneMgr::ms_useCutsceneShadows` (`8ac158`, true) isn't this unit's: its `.data` is far from `musicNameIdAssoc`'s.

**Decided**

- `ms_cutsceneAssociations` isn't defined, as it has a constructor and destructor (PR #548's rule).
- `LoadCutsceneData_preload` has two FAKEMATCHes, both in #887: `UInt8` casts for the upper-casing's unsigned compare (as
  #619), and an `else bFoundExtraCol = false;`.

**Next**

- `config/functions.csv` could move `5af900`..`5afa40` to `CutsceneMgr_overlay.cpp` and `5b1980`..`5b19b0` to
  `CutsceneObject.cpp`.
