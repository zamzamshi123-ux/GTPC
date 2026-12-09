# colfit's MACRO? hint on an assignment is a compound assignment, a qualified callee's row sits at its start, and constant operands leave no row

Family: tools

**Symptom:** colfit
([11-26-0033](2026-11-26-0033-the-originals-text-can-be-rebuilt-from-libgtasas-line-and-column-table-fit-candidates-with-colfit-then-test-the-fitting-text-under-cl-13.md))
or `lines.py --cols` gives a row you can't place with r15c's conventions
([11-26-0033's table](2026-11-26-0033-where-r15c-puts-each-constructs-row-the-column-conventions-round-4-calibrated.md)).
It may be a MACRO? hint on an assignment, a row at an empty column ahead of an argument list, or a gap where an
operand should be. ld4 (#4170) and djb (#4185) calibrated four more cases.

**Try:** read them like this (libGTASA's line and column numbers throughout).

- **MACRO? on an assignment is a compound assignment.** colfit's hint "lib keeps col X over load/op/store where cand
  has [X, op, rhs]" on an assignment means the original wrote `a op= b`, not a macro. In libGTASA's Shadows.cpp
  3042 (CShadows::CastShadowEntityXY), the load, the add and the store all sit on the `+=` at column 27, with
  GetPosition().z's member at 53. That is `pToList[C].z += pEntity->GetPosition().z;`, ours at Shadows.cpp:1743.
  Under cl 13 it was neutral (identical with 4 bracket pairs), so #2735's tag stays.
- **A call's row sits at the start of a qualified callee.** r15c puts the call's row on the qualifier, so a row at an
  otherwise empty column ahead of an argument list can be the call itself. libGTASA's carctrl.cpp 6198 starts
  `CCurves::...(CVector(` at column 13. Its other rows are FindLinkPointer at 60, `+` at 118 and `*` at 127, the last
  being `OldDirY*OldLaneOffset`. 6197 is `(1000.0f / ActualSpeed) * CCurves::CalcSpeedScaleFactor(`, with the
  constant's row at the bracket (44), `/` at 53 and `*` at 88. PickNextNodeToFollowPath's call now has that shape
  (carctrl.cpp:4546-4563), with the same bytes, and #2104's tag stays.
- **A constant operand leaves no row.** Its length can only be read from the next operator's column. libGTASA's
  train.cpp 2862 (CTrain::DoTrainGenerationAndRemoval) is one statement: store at 30, `+` at 59, `%` at 89, with
  rand inlined there. The `+`..`%` gap is 30, the same as Android's, but there is no row at 32 for a load, so the
  left operand is a 26-character compile-time constant where Android has `8`. A stand-in constant expression was
  neutral under cl 13 (0 failed).
- **On a bool-returning callee, `f() == true` and `f()` give the same row.** In r15c's calibration (djb), a bool
  `f()` and `f() == true` give the same code (`cmp r0,#1; bne`) and the same single row at the condition's column.
  For a `signed char` return they differ. libGTASA's AERadioTrackManager.cpp 3155:7 is
  `blx LaRiotsActiveHere; cmp r0,#1; bne` and so can't tell them apart. cl 13 can. In ChooseDJBanterIndex
  (4ea2d0), `== true`, `== TRUE` and `== 1` are 3 bytes off at +c3 (`cmp al,1; jne` against PC's `test al,al; je`).
  The plain test, `!= false` and `!= 0` match. So PC's text tested it plainly (AERadioTrackManager.cpp:2150; #4185
  adds the (RV) note, open as this is written).

Also measured in ld4, under cl 13:

- Named pad locals count wherever they are declared, even after the site they steer. #2101's pad dropped RandomConfig,
  declared after the SF loop, and stayed matched. That pad is now 20 locals, the floor: 19 is off at +76d
  (train.cpp:807).
- Copy-initialising a class local (`CMatrix X = f();`) and direct-initialising it (`CMatrix X(f());`) give the same
  bytes and numbers (#2739's CRope::Update 705/707).
