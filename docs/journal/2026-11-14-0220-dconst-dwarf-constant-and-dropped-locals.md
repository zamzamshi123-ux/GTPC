# 2026-11-14: the original's DWARF const_value and optimised-away locals against our drafts and FAKEMATCH tags (dconst)

## Done

- **Scan** (`/home/owner/.cache/gtasa-pc/helpers/dconst/scan.py`, output `nearmiss/dwarf-const.txt`): every cl 13 game
  draft and every function in src/Game with a FAKEMATCH mention (226 on this main), described with
  `../gtasa-android/tools/locals.py` in-process. For each one it lists the function's own locals with `DW_AT_const_value`
  or no location, against our source: CONSTDIFF (a different single value: only CRope::Render's Alpha, 120 against 128,
  before #2357 landed), CONSTLIT (we write the literal: two, both in Camera.cpp's CamControl), CONSTMISS (25), DEADMISS
  (unused locals we lack, 90), DWARFONLY (in neither Android's text nor ours, 53), OURSONLY (our locals the DWARF doesn't list, mostly renames and the known dummy
  locals). clang's `= const 0` on counters and flags we assign several times and the missing locations of SROA'd
  vectors are noise (789 in a first pass), so they're left out. `inl.py` does the same for the locals of INLINED helpers
  against our helper's definition.
- **#2189 closed**: `CVehicle::ProcessBoatControl` (6dbce0) matches with CMaths::Abs at the four move-speed tests, as
  Android has them, once the thrust block has the four locals the DWARF lists and Android's text dropped (symptom of
  this time).
- **#2132 closed**: `CTimeCycle::CalcColoursForPoint` (5603d0) matches Android's test-and-pass of the sky bottom red
  table once InterpColorFloat / InterpValInt / InterpColorInt have Android's named results (`float color`, `float f`; the
  DWARF lists them in every inlined copy). Every TimeCycle function still matches, and InterpValInt keeps its bracketed
  products (without them one Interpolate function is off, with or without `f`).

## Looked at, not changed (evidence on each issue)

- #2323 (6f86a0): the DWARF has exactly the draft's locals minus the three references, plus DerailSpeed/BendyLimit. On PC
  those two are .data statics, and as function-level statics they change nothing (664 bytes without the references).
- #2344 (4185c0): Android's unused `float fSuspensionDistSqr = 1.0e24f;` is the DWARF's and changes nothing. The
  DWARF has no `k`, but `i` for it is 22 bytes off.
- #2340 (4f0000): CalculateVolume's `Distance` is the DWARF's, and it changes nothing with or without the brackets.
- #983 (6419f0): CreateSubTask's `pSubTask` result shows only in clang's inlined copy, and PC calls it out of line.
- 6997e0 CCover::Update: the DWARF's one top-level `i`, no bCanBeUsed, const sector bounds, a `CPtrList &List` and
  `CEntity *pEntity` are all neutral (13 bytes). The gap is a tv order.
- 629920 CTaskSimpleFight::ProcessPed: the DWARF declares currentCombo in two blocks, which is 81 masked against 12. The
  original computes it ahead of the chainsaw test, and declaring it there is 46.
- 72cae0 CWorldScan::ScanWorld: CalcNewDeltaVal's `delta` changes nothing.
- 5618d0 UpdateVariables, 5d8cd0 pluginEnvMatStreamWriteCB: the DWARF agrees with what earlier passes tried (one
  `millisecondsElapsed`, no clipped local; tempData in its own block at line 1225 with five lines above it this source
  doesn't show).

## Learned

- DWARF-only locals are a natural source of symbol counts, where Android's text has dropped dead code (wake and
  camera locals in the boat's thrust block). So are named results in inlined helpers, which count once per copy. Check a
  count FAKEMATCH's function and its inlined helpers against locals.py before reaching for dummies.
- Not everything counts. Function statics don't. Unused or copy-only floats don't move C2's tv temporaries. The
  FAKEMATCH dummies of 6b9250 (#2345), 48b590 (#2351), 6f7900 (#2101) and the PickNextNode drafts (#2104) have no DWARF
  local behind them: the DWARF lists exactly the draft's locals there (6b9250's only extra is a bare `float
  fMoveSpeedMag;`).
- Helpers: `/home/owner/.cache/gtasa-pc/helpers/dconst/` (scan.py, cmp.py = one function's DWARF locals beside ours and
  Android's, inl.py, vfile.py = whole-unit variant runner, v/ = the variants tried).
