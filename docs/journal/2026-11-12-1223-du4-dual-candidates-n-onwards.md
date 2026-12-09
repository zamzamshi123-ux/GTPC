# du4: rewritten drafts in Game/N* onwards against Steam

**Done:** ran `dual.py SOURCE ADDRESS --nonmatching` on the 21 drafts of `config/rewritten.csv` in units `Game/N*` onwards
and outside `Game` (not Audio) that nobody had claimed, after #1971 gave them Steam rows. Of st1's eight leads only
`683ad0` was in this area, and it's already matching; `4cad90` is Game/ModelInfo's (du3 took it).

- `665760` and `673540`, the TaskGangs.cpp and TaskGoTo.cpp copies of `CTaskComplexSeekEntity<T>::ControlSubTask`,
  matched with cl 13 and with VC10 against Steam's 68eae0 and 69e480 once the in-water test sets `pBoatStandingOn` to
  NULL again (`docs/symptoms/2026-11-12-1222-a-local-set-null-again-in-the-skipping-branch.md`). cl 13 gives the compact
  exe's bytes exactly, so both were accepted, not recorded as dual. The script10.cpp copy (`46f800`, rewritten) and the
  script9.cpp copy (`496760`) are Game/Control's, left to du3's area.
- `6f9de0`, asm, is `CPlantSurfPropMgr::GetSurfProperties`, Android's form in PlantSurfPropMgr.cpp; it matches with
  cl 13 and is dual too, accepted.
- `73af00 FireOneInstantHitRound`: closer on VC10's side (363 bytes to 50) with the position read through `pHitEntity`
  (`docs/symptoms/2026-11-12-1224-vc10-reads-the-matrix-twice-through-the-uncast-pointer.md`); Steam keeps the y-before-z
  store order cl 13 misses, so that's the source's too.
- `5d13e0 GenericSave` and `5f5a30 GetIsLineOfSightClear` can't be dual: Steam's source for them isn't 1.0's
  (`docs/symptoms/2026-11-12-1223-steam-has-other-source-for-some-functions.md`).
- `612f90 ChooseCivilianOccupation`: Steam's ending is 1.0's, and VC10 makes the same `sete` / `lea` of it as cl 13.
  `5fc4a0 CPedGroupIntelligence::Process`: two spots on VC10's side. Both drafts' comments say what was tried.

**Left:** the rest differ from Steam by hundreds of bytes on VC10's side or more, or are claimed (zsrv's `70c750`,
`73d1e0`, Vehicle.cpp and Automobile.cpp; zyqvolt's TaskPlayer). The libjpeg functions are D3DX's, not the game's, and
the MD5 object is prebuilt (du2's finding); `403d60` is the compiler's `vector constructor iterator`, left in asm.

**Next:** the other two ControlSubTask copies with the same change; for the near drafts, compare VC10's
instructions with Steam's ignoring addresses, as a byte count is mostly the shift from the first difference.
