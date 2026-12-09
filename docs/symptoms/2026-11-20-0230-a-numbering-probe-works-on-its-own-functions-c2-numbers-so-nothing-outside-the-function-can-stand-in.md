# A numbering probe works on its own function's C2 numbers, so nothing outside the function can stand in for it

Family: locals

**Symptom:** a function matches only with a FAKEMATCH probe that makes no code: a false flag's dead block, `KeepIt`
calls, a dead temporary, an always-true test, a run-once loop (class D of #3296). The unit's symbol serial also changes
code ([count-fragile functions](../decompiling.md#count-fragile-functions)), so a real statement in an earlier function
of the file, backed by libGTASA's rows or DWARF, looks like a way to give the same numbers.

**Seen (crF, 2026-11-20, on 8b0984c97):** it can't. 16 pieces in 14 functions were measured: #2116, #2674, #2721,
#2730, both of #2739's blocks, both of #2740's pieces, #2748, #2751, #2781, #2881, #2970, #1208, #2303 and #2732. Each
piece was taken out, and the unit was compiled with the logging compiler at 64 top-of-file shifts (`/FI` of 0 to 63
`extern int`s, as in [00-38](2026-11-20-0038-a-count-fragile-function-changes-only-when-its-unused-temporaries-release-order-does.md)).
That was 1024 compiles. The function's asm was compared with the frame offsets resolved through the listing's equates,
and with labels and numbers renamed by first use.
- Every function gave one asm across all 64 shifts, and never the matched one. Without the piece the function doesn't
  depend on the serial at all, so no count of declarations or statements ahead of it gives the piece's effect.
- With and without the piece, the release order of the unused temporaries (`refs=0`) was the same. The piece doesn't act
  through the one channel the serial has.
  - The exception is #2970's `KeepIt(i);`. Its instantiation costs 4 serial numbers, so PrintMap's string literals move
    4 buckets.
  - To test that case, 0 to 63 `extern int`s went right before PrintMap itself, which moves only its own symbols and
    literals, like a statement in the function before it. That gave one asm, never the matched one.
- In 8 of the 16 (7 functions) the unused temporaries are all constants (UpdateCarAI, TestSphereTriangle,
  UpdateCarOnRails, UpdateVirtualChannels's two, CreateRoadBlockBetween2Points, PositionPedOutOfCollision), or there are
  none (PlayBackThisFrameInterpolation). By [00-38](2026-11-20-0038-a-count-fragile-function-changes-only-when-its-unused-temporaries-release-order-does.md)
  no declaration anywhere can move such a function.
- What the pieces move instead is renewed for each function. They move C2's pools of 32 (#2116's spill `tv3884` against
  `tv3852`), the late value numbers past a 1024 or 2048 wrap (#2730, #2739, #2740, #2781, #2881), and the locals-class
  numbers (#2674's `KeepIt`). #2674's 8 bytes are a frame-slot choice, `[esp+1ch]` against `[esp+14h]`.
  - cfa's class swap (2026-11-25) sorts some of these further: written as `if (0)`, #2739's first block and #2748's
    still match, so they act through the locals' numbers (split members numbered at a direct read in the IL), not
    late value numbers. #2740's dead block stops matching as `if (0)`, so it is the late temporaries. #2303's tests
    match as `if (1) if (1)`, so they act through the inliner's frequency alone
    ([11-25-1407](2026-11-25-1407-swap-only-a-code-less-tests-class-to-find-which-pass-it-steers.md)).
- #2739's dead calls at the end of `CRope::Update` turn the `DampingFactor` product at the top of the function (line 566).
  So the numbers come from the whole function, but from nothing outside it.
- The D-H pieces steer the inliner. The site's weight comes from its frequency in the caller, against the callee's
  fixed cost and a threshold of 74 (`inlT=74` on every `caller` line of PlayerPed, Ped and Physical; it never varies).
  - #1208: `HandleSprintEnergy` has weighted=124 with the always-true test and 72 without it, and is inlined at 72.
  - #2303: `operator-` has weighted=82 with the two tests and 29 without them.
  - No unit-level budget exists for an earlier function to use up.

**Try:** look for the replacement in the function itself (or in an inline it calls), never in an earlier function or a
header. The same holds for any probe whose function gives one asm over a 64-shift sweep without it. A backed local the
DWARF declares and the text lacks is the first thing to try. In `CRope::Update` the ped search's `float Dist` (libGTASA
line 878, in the block with `PickUpCoors`) keeps every byte. It doesn't stand in for either of #2739's blocks, as each
one alone still changes the code.

A dead store of a constant can't stand in either, as it doesn't number anything. In `CPhysical::ApplyCollision(CPhysical
*)`, libGTASA's location list for MassMultA starts at `=1.0f`, from the same address as MassMultB's initialiser. An r15c
splice of `float MassMultA = 1.0f;` into Android's file reproduces both lists (dst's lead, #3535). Under cl 13 the
initialiser and a `MassMultA = 1.0f;` store before the first test both give, without #2116's dead temporary, exactly the
asm with nothing added, and with the temporary they give the matched one. So the initialiser is backed and free, and the
temporary stays.

The kit is in `~/.cache/gtasa-pc/research/crF/bin/`. `sw.py` runs the sweep with exact frame offsets. `mkvar.py` writes
sibling variants (`--dead N` drops a `bool x = false; if (x) ...` block). `fnpad.sh` puts pads before the function,
`batch.sh` and `exp1.sh` run the 16 cases, and `logdiff.py` compares two logs.

**It still holds with the real PCH, in the unit's own stream, and in the middle of it (prb, 2026-11-22, no PR).** crF
swept 64 top-of-file shifts before the PCH. prb repeated the test for the 17 count-probe tags (#2116 #2721 #2730
#2739 #2740 #2748 #2751 #2781 #2881 #2970 #2735 #2443 #2340 #2344 #2345 #2371 #2671) on 6621b8cec with cam3's #3832.
It used crY's and crZ's later methods. Each probe was removed, the probe-less unit was logged, and its release-order
classes were counted over 64 top-of-file and 64 own-stream shifts
([11-22-1155](2026-11-22-1155-no-header-count-gives-a-backed-form-pcs-bytes-most-tagged-functions-have-one-release-order.md)).
One try-func ran per class, and mid-unit classes were tried with real `extern int` pads where a header or an earlier
function could give them
([11-22-1436](2026-11-22-1436-a-declaration-in-the-middle-of-a-unit-doesnt-give-a-backed-form-pcs-bytes-either.md)).
That was 48 mid-stream compiles: ahead of `g_fx` for #2116, PrintMap for #2970 and `g_surfaceInfos` for #2345.

- Nine of the probe-less functions have one class, with no unused constant a shift moves, so no count of any size
  can change them. They are TestSphereTriangle, UpdateCarOnRails, UpdateVirtualChannels,
  PlayBackThisFrameInterpolation, CreateRoadBlockBetween2Points, CastShadowEntityXY, CAESoundManager::Service,
  CPlane::PreRender and CreateRoadsignAtomicA. CReplay::ProcessLookAroundCam has two, and the second was tried.
- The other seven (ApplyCollision, CRope::Update, FlyingControl, PrintMap, ProcessColModels twice, and
  CBike::ProcessControl) have 6 to 30 classes. None matched at any of them. Where the class varies, only the
  function's constant pools move, and the instructions that differ stay the same.
- libGTASA's locals, with abstract origins followed, are all in our text. Our only extra locals are the tagged pads
  themselves. None of the 17 functions is in abs's scope-depth list (#3827). So the function-local route has no
  backed material left either.

So a numbering probe in a function body can be paid only inside that body, by a statement, local or expression form
the original had. File-scope count payments
([11-19-2311](2026-11-19-2311-a-count-payment-is-a-declaration-libgtasas-dwarf-has-and-no-libgtasa-unit-defines.md))
never apply to these tags. prb posted a release on each of the 17 issues. Kit: `~/.cache/gtasa-pc/enum/prb/`
(`bin/variants.py`, `bin/psweep.py`, `bin/midtest.py`, `bin/dwloc.py`; results in
`~/.cache/gtasa-pc/enum/prb-result.txt`).
