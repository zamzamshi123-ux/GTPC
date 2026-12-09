# A constant assignment written last in each arm can cost every constant its register

Family: locals

**Symptom:** a big function's constants (CamControl 527fa0: 0x12, 2 and 6, which the original loads into ebp, ebx
and edi at one block and reloads after a call) all come out as immediates, and the colour log shows each of them
dropped in the first pass and cut into pieces that lose their registers later. Elsewhere, a local that's set to a
constant in several arms (`DoorWeAreUnder = 1`) has its `mov reg, 1` in each arm's FIRST block in the original,
ahead of the arm's branches, and, in one arm, its spill store inside an earlier block's float sequence; ours sets it
once in a shared tail (the copies cross-jumped) or at the join after an `if` whose body makes calls.

**Try:** the assignment first in each arm. Where the def sits decides the local's range: written after an `if`
whose body calls out, it doesn't cross those calls; written before, it's live across them, is spilled (the store
right after the def, a reload at the join), and interferes with other ranges in a different way. In CamControl the
one move in the car garage's zone arm took rank-drafts from 647 to 596 (masked 86 to 54), and the same order in all
six door arms of both garage blocks to 572 (masked 19), with the three constants in ebp, ebx and edi from 5280a8 as
the original has them. A gap in constants' colouring can be a range far from their
uses: before hunting for the constants' own form, diff where each constant-valued local's def and spill store sit.
Android's text had the assignments last, and libGTASA's line-0 rows can't settle it, so the order is invented.
