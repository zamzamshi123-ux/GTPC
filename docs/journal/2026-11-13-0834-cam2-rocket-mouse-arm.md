# 2026-11-13: cam2: Process_Rocket matches; the mouse arm of Camera.cpp's input code is a flag tested twice

**Done.** `CCam::Process_Rocket` (511b50, #26) matches, 724 bytes off before. `CCam::Process_1rstPersonPedOnPC`
(50eb70) is 37 bytes off, from 778, still a draft.

**Learned.** The mouse arm that earlier passes couldn't place is the second half of two `if`/`else` statements joined by
a `bUsingMouse` flag (docs/symptoms/2026-11-13-0834-an-else-arm-after-the-join-*). Read from the asm before any
variant: both tests jump to the far arm, and the far arm computes its two locals ahead of the products. Three wrong
turns on the way, each ruled out by one batch: the join's code in both arms (the tails don't merge, and the join's
`fxch` says both offsets arrive on the x87 stack), a negated condition (cl gives the same code for `!(a && b)`), and a
flag set and tested with nothing between.

Then the logs gave the rest in two steps: the `commute` line showed a named `fFOVScale` ranked under the global
acceleration (so the scale is the expression, written out), and the frame's order needed that expression to be one
temporary in both arms (six references against `fStickX`'s four).

`Process_M16_1stPerson` (5105c0) has the same input code, but the form alone makes it 0x34 bytes longer with as many
differing lines: its differences start at the first instructions (the four constants' slots), so it's unchanged, with
a note. `Process_FollowPedWithMouse` (50f970) and `Process_AimWeapon` (521500) read the mouse in their own ways and
weren't tried.

**Pins.** With gHCM's `extern` ahead of the statics (#2184) the accept moved nothing: gHCM 10, gHandShaker 56, TheText
28 on this main before and after, and the three functions match.

**Next.** 1rstPersonPedOnPC's last 37 bytes: one turn of the scratch registers in its head-bone and ResetStatics code,
and `HeadDiff.Magnitude()`'s x and y squares the other way round. M16_1stPerson from its first instructions.
