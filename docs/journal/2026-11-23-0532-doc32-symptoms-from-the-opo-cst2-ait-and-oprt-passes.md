# 2026-11-23: symptoms from the opo, cst2, ait and oprt passes (doc32)

**Done:** wrote up the rules from opo #3889, cst2 #3890, ait #3895 and oprt #3897 that no symptoms file
had yet. I checked them against main (0fd9dd462, then with #3897 merged in), against libGTASA's rows
(`tools/lines.py --cols` in ../gtasa-android), against the DWARF's inlined call lines and locals (ait's `kit/inl.py`), and against the passes'
own files.

New file:

- order: [cl 13 and VC6 sort a simple commutative pair themselves](../symptoms/2026-11-23-0524-cl-13-and-vc6-sort-a-simple-commutative-pair-themselves-so-libgtasas-operator-columns-choose-its-written-order-and-the-swap-needs-no-tag.md).
  It covers opo's 118 same-byte swaps, the two-swap row decided by the instruction at each column (DoBoatSplashes
  Vehicle.cpp:5397, AffectColourWithLighting Shadows.cpp:4788/4791) and clang's `2.0f * x` as a `vadd`
  (WeaponEffects.cpp:541:29). It adds oprt's VC6 result, the free term order of CRope::Update's three-term sum, and
  where the written order still matters (rank ties, call operands, `&&`). opo and oprt are one file, as the brief
  asked. No existing file said a simple pair's written order is free and needs no tag, so I extended none.

Extended rather than duplicated:

- 11-23-0230 (cast type DIEs): cst2's typedef-named and instance-named DIEs and the cost of a new typedef, the
  tail-merged arms (IsInACarOrEnteringOne's one GetTargetVehicle at 4894, KillPedsGettingInVehicle's 2847:8 and 2855:9
  with call line 2854), and a constant store's column as the cast's spacing (script11.cpp:3095:53, script.cpp:1544:58
  and 1546:52).
- 11-20-1049 (assignment inside a condition): ait's column rule, test column + `len("(x = ")` (TaskAttack.cpp:3236,
  AERadioTrackManager.cpp:3421, fxLoad.cpp:86). Also the separate statement an inlined call line backs
  (Vector.cpp's Normalise, call line 65 before 66:6), and the `while` keyword's column with both `fopen`s at
  PostEffects.cpp:3107:18.

**Learned:** opo's "cl 13 commutes simple `+`, `*`, `==` itself" holds for its 118 statements, but it isn't true of
every pair. The operand-order section and 11-20-0048 show a tie keeping the written order (IsPtInTriangle2D, 2
bytes), and operands first referred to in the expression are numbered left to right. So the new file says to try-func
the whole file after every swap. It doesn't say that no swap can change bytes. ait's "126:13 one column" for
UpdateParameters doesn't apply: the getter is inlined (AESoundManager.h:131:35), so row 126 has no column to measure
the gap from.

**Decided:** I didn't write up cst2's IsFleePedTask or GivePedScriptedTask as rules of their own. Both are the
const-cast rules 11-23-0230 already had, so they went in as one closing line. I left out opo's 152 one-length-change
rows and ait's one-column macro sweep, which found nothing new.

**Next:** fold the new file's tie caveat into decompiling.md's operand-order section when the symptoms are next
folded by hand. #3897 merged while I wrote this, so the file cites Ropes.cpp:674 as it is on main.
