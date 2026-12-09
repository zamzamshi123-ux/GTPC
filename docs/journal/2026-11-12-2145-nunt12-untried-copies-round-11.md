# 2026-11-12: Untried copies, round 11 (nunt12)

**Done:** after #1890 freed carctrl, Vehicle, Automobile, WaterLevel, Trailer, replay, QuadBike, train, darkel, script and
Transmission, and #2059 moved 17 header drifts to Android's form, re-ran the full fixed sweep (`sweep7all.py`,
`ulistall.py`) and the object-order method over the freed units. Of those, carctrl and script are still touched by an open
PR (#2063), Vehicle and Automobile by #2019, and Trailer by another agent's worktree, so the free ones were WaterLevel,
replay, QuadBike, train, darkel and Transmission. 9 functions match:

- darkel.cpp (1): `CWeapon::GetWeaponType` (`43ce80`). The object already wrote it between GetModelIndex and GetWeapon;
  the sweep only listed it among a dozen `mov eax, [ecx]` names. darkel.cpp is the lowest of the ~20 objects that emit it.
- replay.cpp (1): `CEntryExitManager::GetEnterState` (`45b100`, round 8's lead), with `CReplay::Update` reading the state
  through Android's getter instead of `ms_exitEnterState` (Update still matches).
- AESoundManager.cpp (3): `CAESound::GetDistanceFromCamera`, `GetDistanceFromCameraLastFrame` and `GetDoppler`
  (`4eef50`-`4eef70`). They come out since #2068 bracketed their returns and GetRelativePlaybackFrequencyWithDoppler
  calls them.
- ObjectData.cpp (1): `CBaseModelInfo::GetDynamicIndex` (`5a2c80`, `movsx eax, word [ecx+10h]`). It became byte-equal
  when #2059 gave it Android's `int` return. ObjectData.cpp is the only object that emits it.
- PlantSurfPropMgr.cpp (3): the `CPlantSurfPropMgr` constructor (`6f9db0`), destructor (`6f9dc0`) and `Shutdown`
  (`6f9dd0`). They're the file's own empty functions, not copies: Android's file has constructor, destructor, Shutdown,
  GetSurfProperties, and the exe has `return this`, `ret`, `ret` right before GetSurfProperties (`6f9de0`). The two
  `ret`s are named in that order, and our object writes them in it too.

**Decided:** left:
- `4eef40`: `CAESound::GetRollOffFactor` (`fld [ecx+18h]`, the slot between GetpAudioEntity and GetDistanceFromCamera).
  Android reads it through the getter in `CAESound::CalculateVolume`, but with the getter there CalculateVolume (4efa10)
  is 73 bytes off: the GetPositionRelativeToCamera call's `add esp` moves into the x87 code that follows. That's true
  with or without Android's `Distance` local, with the volume sum in either order, and with other member reads swapped for
  getters (15 combinations, 73 to 89 bytes). The original must use the getter somewhere else in that file.
- `45b0d0` (replay.cpp's run, `mov dword ptr [ecx+30h], 0`): this sets CAnimBlendAssociation's `m_cbType` to
  ABCB_NONE, but Android has no inline that does that, so it has no name.
- `6e52d0`: WaterLevel.cpp's `CRenPar::InterpolateAll` is 11 bytes off as Android writes it (one `movsx` scheduled
  early). Almamu's lo1 claimed it at 21:31, before this round got to it.
- `6a0590`, `6d09c0`, `6d0a00`: these sit in Automobile.cpp's and Vehicle.cpp's runs, and #2019 is open on both units.
  `463710` (script.cpp's ShopLoaded getter copy): #2063 is open on script.cpp.

Checks: `build.py` matches, `try-func.py --all` 0 failed, `build.py --nonmatching` links. No header changed, so the
count-fragile functions (55a780, 5f8180, 518500, 51b120) can't move, and the full build confirms they still match.
Helpers: `/home/owner/.cache/gtasa-pc/helpers/nunt12/` (round 10's, repointed, plus `var.py` for whole-file text
variants of one function).
