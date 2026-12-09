# Class K needs proof in the function's own bytes or an artifact only a use explains, and emission order alone isn't that proof as K is written

Family: tools

**Symptom:** a dead block (`if (0) { ... }`) or a dead store makes a function match, or makes it come out where
the original has it, and the pass wants to land it untagged as class K. Round 8 did this three ways: #4214's dead
store (accepted), #4211's three and #4215's four `if (0)` emission holds (tagged after the audit, #4216).

**Try:** read K's exact text, then name the proof.

- **The ruling** (Almamu, #3296, 2026-11-20 03:11Z, comment 7029184317): "**K extends** to dead code, or a dead
  store, that the PC binary proves was there, where mobile compiled it out or the code is PC-only."
  CONTRIBUTING.md's K line has it as "dead code or a dead store the PC binary proves was there, where mobile compiled
  it out or the code is PC-only (K; extended 2026-11-20, #3523)", and ends the list with "Pads, dead blocks kept only
  for C1/C2 numbering, volatiles, invented helpers and forms the evidence contradicts stay tagged". The 2026-11-24
  ruling keeps "dead code or always-true tests that exist only to steer the compiler" tagged.
- **What counts as proof** (fmd's write-up on #3296, comment 7026656180, which the ruling took up): "the PC binary
  proves that the dead or unknown code was there, through a store, a test, a held register or a frame slot that the
  plain text doesn't leave".
- **What doesn't** (the same write-up, class D-P): "Nothing in either binary shows code there. The bytes only show
  that the original's text had a different count of temporaries somewhere, which any text difference could cause."
  D-P's own ruling (Almamu, #3296, 2026-11-20 03:53Z, comment 7029879415) is "**pay them off**": each probe "is to
  be replaced with backed changes, such as DWARF locals, Android/DWARF declarations or backed removals", and "Probes
  that can't be paid stay with their measured windows". "Room is not evidence" (#3418).
- **Content needn't be proven.** #533's `throw()` and #2712's guessed EscapeWaveLocals are accepted. But every
  accepted site has its proof in the function's own bytes (#2712's four escaped copies), or an emitted artifact that
  only a use explains, with backed content: #3017's CColAccelItem constructor COMDAT (5b2ab0), Android's own
  `new CColAccelItem[...]`, and the constructor inlined at libGTASA's ColAccel.cpp line 63.

**Passes K** (#4214, dbg): UpdateVirtualChannels' dead store (main's AEPCBankLoader.cpp:501-511,
`pLoopTimes[VirtualChannel] = LoopStartOffset;`, overwritten two lines below) is a held register. The proof and
aud92's sweep are in
[11-27-0130's held definition](2026-11-27-0130-a-dead-store-that-keeps-a-value-a-variables-definition-is-told-from-a-numbering-probe-by-sweeping-the-numbering-with-and-without-it.md).

**Fails K as written** (aud90, 2026-11-27): emission order. The seven `if (0)` bodies (main's pathfind.cpp:640 and
:2301, Range2D.cpp:50, Range3D.cpp:48, TxdLoad.cpp:324, Shadows.cpp:2347, glass.cpp:298):

- No byte of any of the seven needs its block. Each compiles to the same code with or without it (a bare `ret`,
  `ret 8` or `ret 4` for #4211's three).
- Where it comes out is a whole-unit inference through the emission model (the late batch, the include set, the PCH
  offset gap). #4211 added Debug.h and Vector.h includes to Range2D.cpp to make the hold. That's D-P's footing: the
  text differs somewhere.
- The part that works (the late reference) was found by a hold/no-hold sweep, which is a probe's method. h0 measured
  that an empty body, the loops alone, the counter alone, `DebugLine3D(CVector(0, 0, 0), ...)`, floats only, or
  `DebugLine3D(m_vecTopLeft, m_vecBotRight, ...)` don't hold.

So each is tagged `// FAKEMATCH (#4216)` (#4217, merged), and the bodies stay, which keeps link7's gains (3 for
#4211, 4 for #4215). Tagged dead code is allowed as a last resort.

**The open question for the maintainer (#4216).** Three of the seven have more than order. libGTASA's DWARF keeps the
compiled-out block's locals: CheckGrid's Neighbours, Node1 and Node2 (never live) and IsolatedNodes and bAssertAtEnd
(constant 0), TxdLoad's filename, i, pZero and dirInfo, and Shadows' SpriteCoors, GroundZ, DistX, DistY, Dist,
ColourMult, Red, Green and Blue. That proves mobile compiled code out there, more strongly than a row gap. It
doesn't show what the code referred to. aud90 calls it the best case for extending K explicitly, and K as written
doesn't cover it. The other four (glass Update, pathfind Shutdown, Range2D and Range3D DebugShowRange) have row gaps
only. #4216 lists three ways out: a ruling that order (with or without DWARF-kept locals) is K's proof, evidence of
the bodies, or dropping them.

**Android's CheckGrid text isn't evidence either** (aud90, `git log -S` in Android's repo): 03b6c29 (#1077) added
`if (Node < 0) { IsolatedNodes++; printf(...); }` tagged FAKEMATCH #697 ("invented"), 3a5a562 (#1714) closed #697 as
undecidable, and b1b08ba (#2293, a naming pass) swapped the printf for the DebugLine3D/GetCoors call, the call that
holds PC's copy. None of these is a PC-forms wave, so it's Android's own text, but it's a stand-in there too. PC's
`if (0)` departs from it for PC's bytes (cl keeps the loop with `Node < 0`).
