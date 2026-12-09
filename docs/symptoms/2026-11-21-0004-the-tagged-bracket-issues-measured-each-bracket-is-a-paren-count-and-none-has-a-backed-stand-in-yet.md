# The tagged bracket issues, measured: each bracket is a paren count, and none has a backed stand-in yet

Family: floats

**Symptom:** a FAKEMATCH bracket that libGTASA's columns rule out (#1766, #2011, #2055, #2302, #2329, #2340, #2344,
#628, #1985, #2371, #2504, #2735, #2818), and you need to know what it does in cl 13 before looking for the
original's form.

**Measured** (crL, 2026-11-21, main 1ce02db95: each function compiled twice with logging cl 13, the build's flags and
precompiled header, once as it is and once without the bracket; `#615` = paren nodes in the function's scheduler
regions, tv = the shift of C2's temporaries after it; kit and logs in `~/.cache/gtasa-pc/research/crL/`, `v/mech/*`,
summary `mech-summary.txt`):

| Issue, function | Bracket removed | `#615` | tv | What it decides |
|---|---|---|---|---|
| #2329 ProcessDummyJet 501960 | `((float)Accel)`, `((float)Brake)` | -2 | 0 | scheduling only: a node between each `fild` and `fmul`; commute weight 3.00db -> 2.00bc, same tree |
| #2329 ProcessPlayerJet 501650 | the two `((float)vp.This...)` | -2 | -32 | the same nodes, and one C2 pool of 32 temporaries back |
| #2055 FightHitCar 61d0b0 | `(pHitCar->pHandling->fMass)` x2 | -2 | -2 | the x87 lowering's `mul lower` swap (local before member), not a number: see 2026-11-21-0004-a-member-read-... |
| #628 SetClump 4c4f70 | `(w0 + w1 + w2) + w3` | -1 | mixed | the sum's tree: the bracket sorts the inner three first, so w1/w2 get tv314/tv313 the other way round; no tv shift can do it (w1, w2, w3 are n, n+1, n+7 and need hash(w1) > pW's 6008 > hash(w2) > hash(w3)) |
| #1985 ProcessSuspension 6afb10 | Vector.h's bracketed `DotProduct` in the roll test | +1 | +1 | the rhino product's two `[tv]` pointers by number mod 4 (crossing a loop: any paren anywhere counts) |
| #2011 DoDoomAiming 73cdc0 | `((...).Magnitude())` | -1 | -1 | line 2796's HorizontalDist sum: `[tv709]` (4008) sorts ahead of the `$T` refs (3860), `[tv708]` (0008) after them; the length passed straight (the DWARF's form) is -2 parens, tv -2 and every later local's number -1 |
| #2302 ProcessAIHeli 4fee20 | six of `(((((((xy + 1.0f)))))))`'s pairs | -6 | -6 | the first long block's 82-node region edge (scheduler), plus every later tv |
| #2302 (Apache arm) | `(20.0f * AudioLog10(...))` | -1 | 0 | one node in the Apache block: the frequency push after the volume load |
| #2340 Service 4f0000 | both frequency-product brackets | -2 | -2 | late-temp count mod 4 (#2579's pair 81 apart) |
| #2344 ProcessColModels 4185c0 | the y and x products | -2 | -32 / -11 / -42 | lines 2863/2876: `[tv2694]` (8008) before a value tv (6480) with them, after it (0008) without |
| #2371 PreRender 6c94a0 | `(fRotationDirn * m_fPropellerAngle)` | -1 | mixed | renumbers most of the function's commutes (692 lines change shape), the hydraulics test's loads among them |
| #1766 GetIsLineOfSightClear 56a490 | `((vecEnd.y - vecStart.y))` x2 | -1 | -1 | no commute changes; the x87 stack's `order` numbers and one node |
| #1766 ProcessBoatControl 6dbce0 | `((m_vecTurnSpeed.x * TurnResistance.x) - ...)` | -1 | -1 | line 4019/4020's `[tv]` against TurnResistance.y/z flips (8008 -> 4008 against 75e0), and the bytes differ first at +1178 (an `fstp` among pushes: the region) |
| #1766 GeneratePedCreationCoors | `(TestDist * TestDist)` | -1 | -1 | line 1005's link-index sum: `[tv683]` (c008) needs to be 3 mod 4 |
| #1766 Process_Editor | `(XValues * 0.02617994f)` | -1 | | not a count: without it cl folds `* k / 19.0f` into one multiply |
| #2735 CastShadowEntityXY 7086b0 | ForwardTX/SideTX, or Points[0]'s two | -2 each | -2 (and pools) | 116 commute lines change shape either way |
| #2504 ApplySpringCollision 543c90 | ours against Android's nested product | +1 | 0 | a different product tree (fold of 0.008f * 2.0f and its operand order), not a bracket count |

So every one of these is a `paren` count (a scheduler region or a C2 number) except #2055 (the lowering swap), #628
(the sum's tree), #1766's Process_Editor and #2504 (constant folding and tree shape). By the paren rules
(2026-11-21-0004-a-redundant-float-bracket-...), only a single-use named float, a `const &` inline, a macro's brackets
or a cast of float arithmetic gives the same count without a bracket, and dead declarations give none. A scan of
each function's DWARF locals against our text (locals with a location that our text uses at most once; `uses.py`)
found none ours writes inline: the remaining ones are in inlines PC calls out of line (CalculateVolume,
CancelVehicleEngineSound, AffectColourWithLighting, FindRegionForCoors' copies) or are already declared.

**Try:** for a count bracket, compute the delta it stands for with `cmp.py` (paren nodes and tv numbers), then look
only for a backed form with that delta: a DWARF local with a location written inline in ours, a file macro, a backed
inline with a `const &` parameter. For #2329, libGTASA's fSpinNorm2 (the value passed, in D3 at the call) is assigned
in both arms of the 0.2 test, so it is no single-use local and gives no paren; locarg's matching spellings of those
roles (#2329, 2026-11-16) still need the brackets. CMaths::MultNorm (#2818): libGTASA declares it in the class
(Maths.h:78) and defines it out of it (254, multiply at 259:10, one tab in), where Sqrt's body (186:9) shows the file
writes `return sqrtf(f);` with a space: `return a*b;` fits that style, `return(a*b);` doesn't, so the column leans
against a bracket without ruling it out.
