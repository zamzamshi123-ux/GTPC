# cl 13 numbers locals by first use as VC6 does, but a block scope renumbers nothing, a named copy is propagated away, and only import-time IL moves split members

Family: locals

**Symptom:** a cl 13 game function's count probe or pad (a dead statement, unused locals) is tagged, and round 4's VC6
levers look like readable ways to pay it: block-scoped declarations renumbering temporaries (v6m, #4172), a named copy
of a value changed in place moving colour priorities (v6d, #4183), first-use order (b2s, #4178)
([VC6 numbering](2026-11-26-1001-vc6-numbers-locals-by-first-use-ranks-an-early-offset-read-by-its-symbols-index-and-renumbers-unevenly-across-block-scoped-declarations.md),
[VC6 colouring](2026-11-26-1001-vc6-a-named-copy-of-a-value-changed-in-place-moves-colour-priorities-the-x87-home-is-a-stack-slot-decision-and-locals-have-scheduler-node-costs.md)).
Do they work in cl 13's C2?

**Try:** only first use carries over. c2b2 measured each lever with a pool-hooked logging cl 13 under the game's flags,
on test units and on the game functions (`fm/c2b2/kit/tv2.py`, `kit/fv.py`). "c0" is early temporaries made, "c1" the
locals class, "late" the late temporaries (k15), all as deltas against the same function without the construct.

- **First use: yes, as VC6.** Locals are numbered at their first IL reference. `float a, b; b = ..; a = ..`,
  `float b, a;` and `float b = ..; float a = ..;` give the same numbers (b 4, a 5) and the same code. Swapping the two
  first uses gives a 4, b 5 and different code (24 to 22 lines). An unused local declared first takes no number, and
  parameters are numbered in reverse (the last lowest). So where a declaration sits is never a lever: only the order of
  first uses, or a new symbol, moves numbers.
- **Block scope: no, unlike VC6.** A block scope shows only in the symbol's name (`_u$371$5`). A bare block, or moving a
  local into one, gives the same numbers and code. What a block can change is how many symbols there are. One shared
  `float t` against a `float t` in each of two blocks is +1 c1 and +1 late, with the same code. Two loop counters against
  one shared `int i` are +1 c1 and +5 late. A block-scoped pointer copy (`unsigned char *dst = mem;` per case) is +1 c1
  per block and adds late temporaries unevenly: +0, +4, +0 and +2 across a 4-case switch, and +8 at the function's end.
  A function-level copy (`q = s` against reading `s`) is +57 late, +27 of them at its first using statement. The code is
  the same every time, because cl propagates the pointer. So in cl 13 the uneven effect lands on the late temporaries,
  not on symbol numbers. The reverse, merging block-scoped duplicates into one function-level variable, is -1 c1 each.
- **A named copy of a value changed in place: +1 local, no register effect.** `int h = w; h >>= 2;` against `w >>= 2` is
  +1 c1 with the same code. For a float (`float h = w; h *= g2;`) it is +1 c1, +2 c0 and +1 late, the same code. In game
  code cl propagates the copy away completely: UpdateVirtualChannels' doubled loop offset as a named
  `LoopStartOffsetBytes`, in all four placements, is the same 72 bytes as no copy. VC6's colour-priority range split
  (#4183) has no cl 13 counterpart.
- **A named local for a repeated expression removes early temporaries.** Naming one `(p->x - q->x)` took c0 from 34 to 25
  and the first late number from 160 to 128 (one c0 pool fewer). The code can change, as the repeat hadn't been merged.
  The reverse, a repeat in place of a local, adds import-time c0 only where cl merges the repeat, and cl never merges two
  inline expansions: `MagnitudeSqr()` written twice in FlyingControl is +0x15 bytes per site.

**Timing decides which split members move** (FlyingControl, 6d85f0, #2881). IL written in the function body (dead code,
written-out sums, merged repeats) makes its c0 at the import. A named local's extra c0, and an inline's, are made later,
after the members' early split has been numbered. Six named sub-results opened FlyingControl's 87th c0 pool (first late
number 3680 to 3712) but moved no split member by 32. Writing both `MagnitudeSqr()`s out in the limit tests and
splitting fTailSlipAngle did move them, to exactly the probe's numbers (airspeed.x 2135, the plane's rudder arm x 2385),
but the frame and constants changed (7222 bytes from +2). A c1 symbol anywhere in phase A moves every later split member
by 1: splitting fLimitSpeedVals in two at the end of FlyingControl took vecAirSpeed.x from 2134 to 2135 and the rudder
arm x from 2352 to 2353. That is why a dead statement can pay a pool and a named local can't.

None of the cluster's tags is within reach (c2b2's per-issue results are on each issue). #2101's four readable merges
(the station and train-loop `float Dist`, bAllFarAway's second `CTrain *pTrain` and second `Int32 *pCarriages`) reach
-4 of the -8 needed, with the same asm. #2104 has no local shared between blocks to split. #2739 and #2748 need first
references moved, which a block can't do in cl 13. #2740's dead store is the 72 bytes above. #2721, #2781 and #2970 need
far larger or more precise changes than any of these levers gives.
