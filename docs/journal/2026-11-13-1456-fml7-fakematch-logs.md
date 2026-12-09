# fml7: FAKEMATCH tags read through the logging compiler (what #2257 left, and older untouched ones)

Went through the issues fml6 (#2257) left untried, then the open cleanup issues with no log-based comment today. For
each, logged the function with and without the workaround (`logging-cl.py` with the build's flags and `/FAsc`) and
diffed the lines of the stage that decides it.

Resolved:
- #957 ProcessDiscCollision: the offset locals only made the differences' values defined before the radius. Sqr's
  argument temporaries are assigned in argument order and the x87 stack loads them in that order (new symptom), so the
  radius squared as a product, with Android's Sqr calls for the differences, matches.
- #1503 TestForPedTrafficLight / TestCrossesRoad: `flags & ANFLAG_X ? true : false` with Android's `UInt8 *` gives the
  byte reads the bitfield cast gave (new symptom). Both still `dual` (VC10 = Steam's 450d70 / 4510d0).
- #800 CustomBuildingDNPipeline.cpp, all five: Android's pass mask and bool gives the byte read; memset's expansion
  makes its own zero ahead of the address (`xor edx, edx` is n=1 in the scheduler's input; Android's stores share the
  test's zero, and a loop of three has a zero of its own but puts `add ecx, eax` first, prio 13312 against 12288);
  nvc's float local is a #615 paren node that puts bForce's load ahead of the fsub; DNInstance's vbSize and the atomic
  copy are the SDK's own idioms (nodeD3D9WorldSectorAllInOne.c, and #687's frame log).
- #1261 CFireManager::Update: with the members read only inside DotProduct, both vectors are split late ($609-$753) and
  z's square wraps the hash (y, x, z); read directly they're split first ($18-$27) and sum z, y, x as the original.
- #1092 ComputeEntityBoundingBoxSegmentPlanesUncached: the parentheses had gone already (Vector.h); what was left was
  the operand order. DotProduct's argument temporaries are numbered in argument order and each product loads the
  higher one first, so the corner is the second argument.

Partly: #795 ConstructTextures. `txd = txd14;` in both arms: the frame is packed before cross-jumping, and txd14 needs 7
references to go ahead of txd18 (6); one copy after the if ties and loses (11 bytes). The two-statement texture copy
gives the first texture a named range that takes esi (one statement gives txd esi). Both untagged; the CLAMP8 macro and
the txd10.. locals stay.

Commented, not resolved: #1208 (inliner weights 54/72/124; the arm stating its own range, `!= RUN && != SPRINT`, folds
and inlines right but its extra GetMoveState shifts $T numbers by 4, 10 bytes at +a3f), #1163 and #878 (the constants
and the integer add/sub are in the IL as written), #1273 (any float in ResultNode's slot does), #1270 (the x term's two
GetPosition temporaries need a first number of 3 mod 4), #1684 (GetPosition's temporary needs one more symbol, mod 8,
ahead of it).

Skipped: #1223 and #2168, #973, #831, #1075 (units our open PRs touch), #1157 (pads), #1233 (EH states, not logged),
#2018 (no stage decides which unused use the original had), #1712 (already logged by fm1), the Almamu issues filed in the
last day and the RenderWare ones.

#687's pass-configuration byte read (CustomBuildingPipeline.cpp) has the same fix as #800's, untried here.
