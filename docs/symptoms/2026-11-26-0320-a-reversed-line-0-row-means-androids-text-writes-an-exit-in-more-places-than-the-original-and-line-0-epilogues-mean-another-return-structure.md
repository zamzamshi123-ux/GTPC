# A reversed line-0 row means Android's text writes an exit in more places than the original, and line-0 epilogues mean another return structure

Family: flow

**Symptom:** Android's text compiled with r15c gives libGTASA's code, but the line-0 rows differ in a way
[11-26-0033 flag](2026-11-26-0033-a-folded-flag-test-can-be-the-originals-test-of-a-flag-it-sets-in-both-arms-and-libgtasas-line-0-stores-show-it.md)
doesn't cover. Either Android's compile has a line-0 row where libGTASA has a real line (a reverse row), or libGTASA's
epilogues (`ldr r11`, `pop`) are on line 0 where Android's sit on the closing brace.

**Try:** read each kind as a statement layout that differs from Android's. l0s (round 4b, no PR) found three.

- **A reverse row.** Android's text has an exit or a statement in more places than the original. In
  `CTaskSimpleGangDriveBy::LookForTarget`, Android's compile puts the `if (!LineOfSightClearForAttack(...))` branch (a
  cbz at +192) on line 0, and libGTASA puts it on 8219:5 (libGTASA's). The IR's branch keeps its line right up to code
  generation. `llc -print-after-all` shows it losing its DebugLoc in BranchFolding ("Control Flow Optimizer"), which
  rebuilds the terminator with an empty location, so the DWARF writer gives it line 0. That rebuild happens in
  Android's control flow, with its three `m_nNextCommand = GCOMMAND_END_NOW; return;` exits, and not in PC's, which has
  one merged health test. PC's text spliced into Android's file gives 0 mismatches and the same 359 instructions, so the
  rows back PC's merged test. The cause can sit blocks away from the row.
- **Line-0 epilogues.** The original's returns sit in another block structure. In `CWorld::CameraToIgnoreThisObject`
  (563f40), Android's `if (door) { return false; } else { ...; switch {...} return true; }` puts both epilogues on `}`.
  With the switch inside the `else` and the final `return true;` after it, r15c gives libGTASA's line-0 epilogues and
  the same code. Without the `else` (PC's text before #4168) or with the final return inside it, there are 2
  mismatches. ol0's #4168 landed that form (main's World.cpp:813), which gives PC's bytes under cl 13
  ([11-20-1528](2026-11-20-1528-cl-keeps-the-block-order-of-if-x-return-a-else-and-changes-it-for-the-inverted-form.md)).
  It didn't change the function's place in the object, though
  ([11-26-0320 held](2026-11-26-0320-a-call-to-a-later-defined-function-holds-its-caller-even-when-the-callee-compiles-to-nothing-and-libgtasas-definition-order-places-what-the-emission-model-cant.md)).
- **A line-0 join after a conditional assignment.** In `CProjectileInfo::Update` at +924, libGTASA has line 0 and
  Android's compile has its 681:73. Android's `bSuperMissiles = pVeh->GetVehicleType() == VEHICLE_TYPE_PLANE;` gives a
  real row, and PC's `if (type == PLANE) bSuperMissiles = true;` gives line 0, as libGTASA does. So a value assigned as
  a comparison and one set by an `if` differ in the line table, and this backs PC's form.

Align the two instruction streams first. r4c's `l0.py` compares by offset, so a single differing instruction (a literal
pool, a changed candidate) shifts every row after it. l0s's `~/.cache/gtasa-pc/fm/l0s/kit/l0a.py MANGLED OBJ` aligns
the streams with difflib first and reports both directions.

decompiling.md's "Line 0" entry says a line-0 row on plain code is clang merging two copies. A branch that BranchFolding
rebuilt is a second cause, and it shows up as a reverse row.

**What the rows can't see.** Line-0 rows only speak where the original's statement layout differs from Android's. The
tags' folded steering forms (`do { } while (0)`, `if (1)`, `true &&`, a goto to a break) leave no IR of their own, so
clang has nothing of theirs to merge or rebuild. l0s swept every remaining tagged function with a libGTASA counterpart:

- #2303, #2672, #2864, #2970 and #4010 have no line-0 mismatches.
- #2820 and #2686 have one each, far from the tagged sites, and each backs a form PC already has.
- #2721's libGTASA function is another algorithm. PC's algorithm is ProcessSphereTriangle's, which has none.

Nothing was due for a cl 13 test. Of #3750's 75 out-of-place functions with a libGTASA counterpart, 6 have mismatches,
and ol0 followed four of them up (see the held file above).
