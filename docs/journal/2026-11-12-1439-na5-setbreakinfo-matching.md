# na5: BreakObject_c::SetBreakInfo matching

**Done.** `BreakObject_c::SetBreakInfo` (59d7f0, #203) matches, with a FAKEMATCH (#2012): `triId` in the second loop is
`uint32` where Android has `int32`. It was 4 bytes off, the first loop's `m_groups[j]` stores with the loaded pointer as
the base where the original has the strength-reduced offset.

**Learned.** The order is decided over the whole function, not by the loop's own source: a scratch file with the first
loop alone gave the original's order, and so did cutting five of the second loop's nine colour stores. Then a sweep of
the other locals' types found it (docs/symptoms/2026-11-12-1438-a-later-locals-signedness-turns-an-earlier-loops-base-and-index.md).
Android's `GetRandomNumberInRange(0, 32) + 256` gives the same bytes as the draft's `(256, 288)`, and its ternary for
`m_numGroups` is 49 bytes off.

**Decided.** Tagged rather than left as a draft: no natural form with `int32 triId` was found, and the tag says so.

**Next.** The other na5 drafts: DrawMessages, CalcCurvePoint, FindSplinePathPositionFloat, CStuckCarCheck::Process,
CalculateDriveAcceleration.
