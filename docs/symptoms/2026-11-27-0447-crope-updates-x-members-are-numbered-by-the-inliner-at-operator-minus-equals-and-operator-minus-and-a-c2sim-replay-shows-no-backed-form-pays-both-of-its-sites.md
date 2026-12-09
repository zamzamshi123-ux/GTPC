# CRope::Update's x members are numbered by the inliner at operator-= and operator-, and a c2sim replay shows no backed form pays both of its sites

Family: floats

**Symptom:** CRope::Update (557530, #2739) matches only with a dead block that reads Diff's and WeightSpeed's split
members first (main's Ropes.cpp:671-675), and with #4067's four invented locals (fSwayY, fParentShare, fFallDist at
main's Ropes.cpp:573-578 and CamToRope at :544) for `WeightSpeed += RopeBaseSpeed`. Without the block, the DotPr sum or
`DotPr * Diff` (main's Ropes.cpp:682-684) loads its operands the other way round.

**Try:** two passes of round 8 (2026-11-27, no PRs) took libGTASA's own text as the start.

- **libGTASA's text needs no probe for three of the four operand sites** (rdt, zsrv's scratch `fm/rdt/k`). That text
  is `float DotPr = DotProduct(Diff, WeightSpeed);` (libGTASA's Ropes.cpp:692, Android has it too) with none of #4067's
  four locals. It's 11 bytes off at +8b9, and only the DotPr sum adds its x and y products the other way round. With
  the rank rules of
  [11-27-0447's rank file](2026-11-27-0447-cl-13-ranks-a-memory-operand-by-its-symbols-rank-shifted-left-8-and-a-product-by-the-higher-plus-twice-the-lower-plus-48-and-pointer-locals-only-take-early-temporaries-away.md):

  | form | `DotPr * Diff` | `+= RopeBaseSpeed` | sum z, x, y |
  |-|-|-|-|
  | main (probe) | right | right | right |
  | pal's written-out `WS.y*Diff.y + WS.x*Diff.x + WS.z*Diff.z`, no probe (4 bytes) | wrong (DotPr 336, below every Diff member) | right | right |
  | DotProduct with #4067's locals kept (15 bytes) | wrong (DotPr 336) | right | wrong |
  | DotProduct with any of the four locals reverted (11 bytes; all 15 non-empty subsets, both argument orders) | right (DotPr 365-396) | right | wrong |

  Reverting a local lifts DotPr into a higher import pool, and RopeBaseSpeed.y and .z are numbered next to
  WeightSpeed's in the same pass, so #4067's locals aren't needed with this text. A written-out sum numbers DotPr
  ahead of its own terms, so it can't meet DotPr's condition (pal); the best of the 48 written-out orders with the
  locals reverted is 8 bytes at +8dc.
- **Where the members are numbered** (rd2, `fm/rd2/k`, correcting rdt's first reading). The x members are numbered by
  the inliner at `WeightSpeed -= RopeBaseSpeed` (operator-=: WS.x `$1666`, RopeBaseSpeed.x `$1673`) and at `Diff =
  pWeightPhys->GetPosition() - aCoors[0]` (operator-: Diff.x `$1685`), main's Ropes.cpp:668-669, not at DotProduct. The
  y and z members (`$2384` to `$2393`, ranking as n - 2048) come in the later commute pass. Between the two: the
  inliner from that point to the function's end, then the commute pass from its top to the site, 13 c0 pools, 7 c1 and
  1 c2 (408, 226 and 9 fresh symbols). The sum puts x between z and y only if `(Diff.x + 2 * WS.x) mod 2048` is in
  [1016, 1024]. It's 921, so the site needs 32 to 34 fewer fresh c1 in between. Two point-loop statements deleted as
  a scratch check (24 fresh c1) moved the gap from -94 to -22, the 72 the model predicts.
- **The c2sim replay as a tool.** rd2 replayed one hooked log with fresh symbols removed or inserted by phase (sim.py,
  sim3.py, sim4.py, with site checks C1 to C4; `c2sim.load(log, 'CRope::Update$')`, as the bare name matches
  UpdateWeightInRope first). The DotPr site holds with import c1 -1 or -2, import c0 +3 to +14 (or -18 to -29), region
  c0 -18 or more, or region c1 -32 to -34. Import c0 are never freed, so they act as if inserted at the start. The
  replay was validated by three scratch edits (not kept): dropping the never-used ObjUp (main's Ropes.cpp:541, c1 -2,
  c0 -1), the pCarriedVehicle local (:730, c1 -1), or the object search's Dist (:940, c1 -1) each fixes the DotPr site and the
  bytes at +8b9, as replayed.
- **The two-site constraint.** Each of those three breaks the ped search's `(PickUpCoors - EndOfRopeCoors).Magnitude()`
  (main's Ropes.cpp:847) x87 order instead, 13 bytes at +110c with no commute decision changed. The ped x member is
  `$2080`, the *first* slot of a c1 pool that operator- opens: any c1 removal ahead of it moves it to `$2015`, the
  previous pool's last slot. Adding one c1 back restores `$2080` but leaves DotPr's gap at 0 or -1 (it needs more than
  0), and dropping two locals breaks DotPr again (24 bytes). Only the c0 route keeps both: import c0 +3 to +14 gives a
  gap of +2 and the ped member at `$2048` (one pool lower, slot 0 kept).

Every backed spelling rd2 tested is code-neutral and leaves the gap at -94 (the line numbers here are all libGTASA's
Ropes.cpp's): the `* -0.0015f` and `* -0.15f` forms (514 and 540), `if (bSitOnGround) { ... }` (543-546), the
copy-initialised CMatrix (705, 707), the RopeBaseSpeed zeroing on its if's line (686), line 549 on one line, and all
of them together. Each adds commute c0
only, and the import is unchanged. libGTASA's `const CVector &GetMoveSpeed() const` changes nothing there. The rest of
the function (colfit with libGTASA's DWARF inline tree) is libGTASA's text, which has none of #4067's locals.
`UpdateWeightInRope(...) == true` (Android's) changes the code (14 bytes at +75e).

So the original's bytes need, against libGTASA's text, 3 to 14 more never-freed c0 before WS.x is numbered with no c1
change. The places the function's text can't show are the PC controls block, where mobile edited it (touch and heli
code, the crane-release call), and an inline called before that point whose PC body differs (GetPosition, CMaths::Pow,
operator*): a header change, with cwprobe --full and link7 as gates. Closest forms: the probe (main), libGTASA's text
11 bytes at +8b9, pal's written-out sum with #4067's locals 4 bytes at +8dc. #2739 stays open.

**Update (rd3, #4226, 2026-11-27):** #2739 is closed. The 3 to 14 never-freed C2 temporaries come from the controls
block's inlined copy of CRope::DoControlsApply, written as a named crane-test local and one `? true : false` return in
place of if/return true/return false, with libGTASA's DotProduct text and #4067's locals reverted. It's readable but
not libGTASA's text
([11-27-0612](2026-11-27-0612-cl-13-an-inlined-functions-return-shape-changes-its-callers-numbering-as-if-return-true-return-false-gives-each-copy-a-return-local-and-one-return-a-c2-temporary.md)).
The line cites above are from before #4226.
