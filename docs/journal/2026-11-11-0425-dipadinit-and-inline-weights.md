# 2026-11-11: diPadInit, and inline weights in DoBoatSplashes and the replay

**Done.** `diPadInit` (7485c0, #335) matches: the draft only differed in `initPads` being inlined after the joystick
clearing loop, and the loop as a `while` keeps it a call
(docs/symptoms/2026-11-11-0425-a-while-loop-before-a-call-keeps-it-a-call-where-a-for-inlines-it.md).

**Learned.** The logging compiler's scores for `DoBoatSplashes` (operator- and Magnitude, 66 against 74) and
`PlayBackThisFrameInterpolation` (ScaleAll, 111 against 74) under about twenty other shapes of their code, none of which
gives the original's bytes and inlining both
(docs/symptoms/2026-11-11-0425-inline-weights-measured-in-doboatsplashes-and-the-replay-switch.md). ScaleAll can't be
fixed in its body: its weight in the camera packet stays 1.29 times its weight in `Extract`, which has to stay a call.

**Next.** For the camera packet, something that makes that switch case hotter than `Extract`'s call site without
changing the bytes. For DoBoatSplashes, a form of the last `||` term that scores like an `&&` term.
