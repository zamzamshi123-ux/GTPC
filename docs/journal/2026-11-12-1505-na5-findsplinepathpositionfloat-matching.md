# na5: FindSplinePathPositionFloat matching

**Done.** `FindSplinePathPositionFloat` (5b2330, #212) matches, with parentheses round the blend's last factor,
`(pPath[ArrayMarker + 1])`, tagged with the redundant-parentheses FAKEMATCH #1766. It was 12 bytes off: the innermost
product of cl's Horner form loaded TimerFraction first (`fld st(5); fmul [mem]`) where the original loads the point.

**Learned.** Scratch files showed that cl sorts a variable ahead of a memory factor whichever way round they're written,
and that only two things keep the point first: a local for it, or parentheses round it alone
(docs/symptoms/2026-11-12-1503-parentheses-round-one-factor-keep-it-loaded-first.md). The local is 103 bytes off in the
real function. Five earlier passes had tried parentheses round terms, pairs of terms and the whole sum, but not round
a single factor. The same sweep over every leaf of `CDarkel::DrawMessages`'s HUD block (51 places) and of
`CCurves::CalcCurvePoint`'s last arm (17), and HUD_Y written five other ways, left those at 3 and 11 bytes.

**Next.** CStuckCarCheck::Process, CalculateDriveAcceleration; CalcCurvePoint's and DrawMessages' scheduling swaps.
