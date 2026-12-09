# 2026-11-23: #3750 (hdr3) paying the hdrstop precompiled header under today's rules

**Asked:** pay #3905 under the maintainer's rule that a payment may only declare things PC has, and that removing
declarations PC doesn't have is a negative payment. Merge main into the branch, take weather.h's Stored\_ statics out
unless the exe has them, re-verify rmd's 44 removals after weather.h's audio headers, and find what's left.

## Notes as I go

- Merged origin/main (945ca6c57) into `tpl-pch-hdrstop-wip`: no conflicts.
- Main's baseline (945ca6c57, built in this worktree): build.py `matches`; `link7.py --compare` 614 of 11810
  functions out of place in 139 objects.
- Stored\_ statics: no PC evidence. No config row (data, labels, aliases, functions.csv) names a `Stored_` weather
  static in any form; the only `Stored_` rows are CClock's. fmp2 (#3939) found the same. Out.
- rmd's 44 re-checked: for SetMask, DrawTriangle, both DrawRotated, DrawSpecialRectForSniper, ClipVertices (CSprite2d),
  mp_CurrentWarpEntryExit, Render, GetActive, FindNearestDoorSectorList (CEntryExitManager), GetColName (CColStore),
  GetPricesLoaded (CShopping): no `name@class@@` or `class__name` in config/, no object in build/src defines or
  references one, nothing in src/ names them outside their header. sprite2d.csv, entryexits.csv, ColStore.csv and
  shopping.csv are all `matching` or `dual`. CAESound::SetHeadroom is absent the same way (but sits ahead of 4e6f60's
  keys).
- A re-scan of every declaration after weather.h's audio include (header-pool.py's scanner over the 16 headers in
  include order: AEWeatherAudioEntity.h, AEAudioEntity.h, AESoundManager.h, AEBasicDefinitions.h, weather.h,
  PC_PlantsMgr.h, CustomCarEnvMapPipeline.h, shopping.h, tag.h, entryexits.h, Rect.h, Vector2D.h, ColStore.h,
  stuntjump.h, loadingscreen.h, sprite2d.h) finds no other out-of-line function or static PC lacks: the constructors
  and destructors left are PC's (CCustomCarEnvMapPipeline's are defined in its .cpp, CPlantMgr's at 5db2f0,
  CAESound's destructor is aliased everywhere), PC_PlantsMgr's Dbg* are matched at 5db550-5db580.
- One difference from Android left there: weather.h's two enums are named here (`eWeatherType`, `eWeatherRegion`),
  anonymous in Android's weather.h (:10, :38) and nothing in src/ uses either name. Making them anonymous costs
  nothing (il-dump, PedGroup.cpp's CTaskComplexSequence constructor the same either way): an anonymous enum is a
  symbol too. Left named.
- With Stored\_ and bLoadingScene out and the 44 out: PedGroup.cpp's key 47810 (main 47873, so -63: -19 for the
  hdrstop change, -44). A first build of that differed in 4e6f60, 51a740 and 5f8180, but by my slip it still had
  weather.h's Stored\_ in (a restore of weather.h from the branch put them back). Without them, try-func on the 14
  fragile units and gangwars.cpp (rmd's 443de0): only Camera.cpp's 51a740 and gangwars.cpp's 443de0 differ, so the
  units sit at +1 from main's fit.
- 63 scratch `extern int`s at the end of the precompiled header (GTASA_PCH_FILE, never committed), i.e. -1 after every
  header: all 15 units 0 failed. So one more symbol taken out after weather.h's audio headers, or in a header Camera.cpp
  and gangwars.cpp both read ahead of their keys, pays it. The precompiled header has nothing more PC lacks after the
  audio headers, so the -1 has to come from a header outside it.
- Camera.h's DWARF block (CCamera, "declared in the original, with no PC function known to be them") has 15
  parameterless declarations PC lacks by the same checks (no config row in either form, no object symbol, no caller in
  src/; Camera.cpp's 296 functions.csv rows are all matched but six eh_unwind funclets). `CCamera::ProcessTestBed()`
  (cost 1; Android's Camera.h:1021 and the DWARF's, but no PC function) taken out: try-func on the 15 units, 0 failed
  each. PedGroup.cpp's key 47809 (main 47873: -64).
- CAESound::SetHeadroom stays (absent too, but ahead of 4e6f60's keys, as rmd found).
- `count-windows.py --shifts -8:8`, this tree: every function matches at 0, the same windows as main's but 4e6f60's
  (-0..+6, main -0..+7) and 710d50's (-8..+4, main -8..+6): 52fe10 -1..+1, 55a780 -0..+1, 51a740 -8..+0, 5f8180
  -1..+4, 5bd830 -2..+8, the other twelve -8..+8.
- `link7.py --compare`: 611 of 11810 functions out of place in 138 objects (main 945ca6c57: 614 in 139); `.bss` 239
  of 241 objects as the original's, COMDATs from a misplaced run 3 of 16173, as main's.
- Merged origin/main again (8fc5426d7). Gates on that tree: build.py `matches` (23343eaae1b8ec10, the patched exe's
  sha256 equal), try-func --all 0 failed, `--nonmatching --link-only` built, check-relocation 0 bytes differ with no
  pointer to explain them, `link7.py --nonmatching --check` exit 0, gen-ide.py --check exit 0, check-build-tools 0
  problems.

## Learned

- A post-precompiled-header shift can be tried without touching src/: GTASA_PCH_FILE with `extern int`s appended
  to the precompiled header's text moves every unit after all of it, which tells whether a payment's last few symbols
  can come from any header the failing units read ahead of their keys.
- When the precompiled header runs out, the last symbols of a payment can come from a header outside it that only the
  units still off read (here Camera.h for Camera.cpp and gangwars.cpp): every other fragile unit's window held 0 and
  +1 both, so the ones that also read it didn't care.
- Restoring a header from the branch brings back whatever the branch had in it: check `git diff` before building.

## Next

- Camera.h's DWARF block still has 14 parameterless declarations PC lacks (GetCamDirectlyBehind, CanWeBeInIdleMode,
  GetMotionBlur, FindCamOrientation, GetFrustumNormals, GetCutsceneBarHeight, IsTargetingActive/0,
  Process_Train_Camera_Control, NoTrainNodeFoundDefaults, FindCamFrontVector, GetFadeTimeLeftMS,
  IsCamShakeScriptRunning, IsFOVScriptRunning, and CCam's in its own block): a reserve for changes after the
  precompiled header in Camera.h's readers.
