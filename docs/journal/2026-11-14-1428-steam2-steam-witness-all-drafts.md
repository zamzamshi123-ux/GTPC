# 2026-11-14: steam2, Steam's build as a witness for every certain-pair game draft

**Done**
- Ran `dual.py --nonmatching --diff` on all 22 game drafts with a `certain` Steam pair (all are rewritten functions;
  the other 68 game drafts have no Steam row) and classified each difference; the table is in the shared notes
  (nearmiss/steam-witness.txt).
- **4eccf0** `CAEScriptAudioEntity::ProcessMissionAudioEvent` **matches** (367 -> 0): the case order both exes' case
  maps give, 1166 as its own case, and Event passed in every call.
- **430050** `CCarCtrl::GenerateOneRandomCar` 166 -> 9 masked: ClosestZ's default before `if (bIsBoat)` with the water
  test turned round, `GetBoundRadius()`, the bools declared in Steam's initialisation order, `DirX = DirY`.
- Notes on 45c4b0 (VC10 is Steam's exactly; only the compact exe's moved copy differs), 4c4570, 46b460 and 63e990.

**Learned**
- A switch's case order is read fastest from case -> block maps of both exes (Steam's jump table, 1.0's compare tree):
  helpers/steamw/dispatch.py, caseord.py. seq.py counted Steam's jump-table bytes as code; seq2.py cuts them off.
- A store Android makes in one arm can be a default before the if in Steam (symptom 2026-11-14-1428-*).

**Next**
- 430050: the Density test's node loads and two slot differences; VC10's operator!= that Steam inlines.
- 46b460: what lets Steam cross-jump 1944's entity-type switch into 1931's.
- 4c4570: what stops both compilers folding the tables' first NULL tests (and gives the second loop's index a slot).
- 45c4b0: a tools-level status for a moved function whose VC10 side is Steam's and whose cl 13 side is the crack's.
