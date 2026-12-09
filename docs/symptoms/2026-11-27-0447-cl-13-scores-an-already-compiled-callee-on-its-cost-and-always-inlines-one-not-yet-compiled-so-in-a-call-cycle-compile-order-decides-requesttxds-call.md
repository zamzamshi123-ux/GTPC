# cl 13 scores an already compiled callee on its cost and always inlines one not yet compiled, so in a call cycle compile order decides RequestTxd's call

Family: calls

**Symptom:** a small inline is expanded in one placement and called in another, though its body and the inliner's
limits are the same. CStreaming::RequestTxd (407100, #4199) is the case: with its body in Streaming.h, RequestModel
(4087e0) inlines it and is 119 bytes off, and with main's body in streaming.cpp (main's streaming.cpp:155-158, tagged
`FAKEMATCH (#4199)`) it's a call, as in the original (calls at main's streaming.cpp:751 and :760)
([11-26-1812](2026-11-26-1812-the-originals-requestmodel-calls-requesttxd-and-no-streaming-h-placement-of-a-precompiled-body-comes-after-a-caller-defined-after-the-whole-pch.md)).

**Try:** look at which of the two was compiled first. rtx (round 8, 2026-11-26, no PR; zsrv's scratch
`fm/rtx/kit/lg.sh`, a logging cl 13 run on the build's real .pch, with `PCHK=`, `NOPCH=1` and `TEXTPCH=1`) logged the
verdicts and the compile order (#n in streaming.obj):

- **A callee already compiled is scored on its real cost.** RequestTxd's body: cost78 19, early 14, weighted 140 and
  524. /O2's limit is early < 14, so it's a call. The same body with a constant argument
  (`RequestAnimations(animFileIndex, STRFLAG_FORCE_LOAD)`, main's streaming.cpp:754) scores early 11 and is inlined
  either way.
- **A callee not yet compiled shows cost78 0 and early -1** (flags 18e9, go=1) and is always inlined.
- **In a call cycle with precompiled partners** (RequestModel with RequestTxd, and with RequestAnimations, which both
  call RequestModel back), exactly one partner is held to the unit's end: the *first one RequestModel references*,
  not the first in .pch order (a body after the class, later than RequestAnimations in the .pch, is still the one
  held). It is compiled after RequestModel, so it gets the cost-0 inline. The others compile in the head run. Two own
  records (a .cpp body, or a header the unit parses itself) are never held: that's the cycle exception. A non-cycle
  precompiled caller of RequestModel placed ahead of RequestTxd is held itself and changes nothing.

| RequestTxd's body | RequestTxd | RequestModel |
|-|-|-|
| main (streaming.cpp:158) | #100, call; RequestAnimations held to #227, inlined | matches |
| streaming.cpp, after RequestModel | #119, call | matches |
| an own header, the first include | #1 | matches |
| an own header, the last include | #95, between SetCdImage (#38) and Empty1 | matches; build `matches`, link7 21 in 14 as main |
| in the class (precompiled) | held to #227, inlined; RequestAnimations #42, early 11 | 119 bytes off |
| after the class | held to #230 | off |

hdr's #3258 reading, that the PCH turns off a recursive-call refusal
([11-25-1543](2026-11-25-1543-a-precompiled-inline-is-expanded-into-a-recursive-caller-where-the-same-body-read-as-text-is-not.md)),
is this mechanism: there's no recursion check (`inline_recursion` has no effect).

**What the original says.** Its copies are 4070f0 SetCdImage, 407100 RequestTxd, 407120 RequestAnimations and 407140
EmptyStreamingFunction1, so both wrappers were compiled before RequestModel and neither was held. Under the rule no
placement of RequestTxd alone gives that: precompiled, it's held and inlined; own, RequestAnimations is held instead
and its copy goes late. The fit is that both bodies were own records of streaming.cpp, read as text after the .pch
(mbo's lead, now covering RequestAnimations). A small own header gives the bytes, but it is an inline in another
header (tagged under the 2026-11-24 ruling), nothing backs it (libGTASA has RequestAnimations in Streaming.h's class,
and pch2's `.bss` says Streaming.h was precompiled), and moving RequestAnimations out of Streaming.h changes the .pch
for every reader. Main's .cpp inline already gives the original's bytes for this reason, so the maintainer may accept
it and close #4199.

**Only inside a cycle** (ino, round 8, 2026-11-27, no PR, `fm/ino/kit/lg.sh`). "Not yet compiled" shows up only where
a call cycle lets the caller compile early: Ped.cpp's ClearLookFlag, which calls ClearLook (main's Ped.cpp:847-848),
which calls it back (:3866-3868), inlines the later partner at cost 0, and streaming's RequestModel also gets
CStreamingInfo's AddToList, InList and RemoveFromList and CTxdStore::GetParentTxdSlot at cost 0 (main's
streaming.cpp:731-762), as it compiles ahead of them. Outside a cycle, the hold rules (the offset gap, a late inline,
a later own record) make the caller wait, so its callee is always compiled first. So compile order can turn a site
into an inline, never into a call. It decides none of the inliner tags' verdicts: each steered callee is compiled
before its caller and scored on its real cost, with costs that don't depend on order:

- #2672: CEventAcquaintancePedHateBadlyLit's constructor #254, AddAcquaintanceEvent #495 (cost78 108, early 50). The
  original's copy of the constructor, 5ff250, is in PedIntelligence's own run ahead of 606ba0, so it was compiled first
  there too;
- #2303: GetHeading #29, SetHeading #36, SetPosition #38 and #315, operator- #41, PositionPedOutOfCollision #327;
- #2820: GetRandomNumberInRange #44 and #45, SetPosition #11 and #71, Magnitude #73, CVector's operators #23-33,
  Update #79.

#2303 and #2820 steer calls, so order can't stand in for their tests. #2303's combined route (a global cooling to send
operator- out, with Get/SetHeading and SetPosition left uncompiled to inline at cost 0) would need
PositionPedOutOfCollision compiled ahead of the precompiled inlines it calls, which can't happen. Their needs stand:
#2303 cooling local to the comparison (g <= 0.285 against g > 0.415), #2820 one more halving at the teargas random
test, #2672 f > 0.229 against 0.0208.
