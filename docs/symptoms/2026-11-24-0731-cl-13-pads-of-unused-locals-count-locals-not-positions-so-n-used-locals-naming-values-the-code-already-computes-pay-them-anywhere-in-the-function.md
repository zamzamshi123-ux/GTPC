# cl 13 pads of unused locals count locals, not positions, so N used locals naming values the code already computes pay them, anywhere in the function

Family: locals

**Symptom:** a function matches only with a tagged pad of N unused locals (`int nUnused1 = 0;` and so on), and
nothing in Android's text or the DWARF backs them. Under the maintainer's 2026-11-24 "Readable is enough" ruling
([CONTRIBUTING.md](../../CONTRIBUTING.md)) a pad is one of the unreadable workarounds that stays tagged, so it's debt
to pay off, not a form to keep.

**Try:** replace the N unused locals with N used ones, each naming a value the text already computes: a call result
that an `if` tests, the right-hand side of an `op=`, or a sub-expression passed as an argument. What these pads steer
follows the function's count of locals, not where the locals are declared. unr (#4058) moved `ApplyCollision`'s pad
after the statement it steers and it still matched. So the used locals can go anywhere in the function. Test each
candidate on its own with the pad cut to N-1. About half keep the bytes, and the rest change the function's own code.
Then put N of the neutral ones in with no pad. Neutral ones add up. The unit's count of symbols doesn't change (N
unused locals become N used ones), so the count-fragile functions keep their windows, carctrl.cpp's among them. Only
locals a person would write remove the tag. See the correction at the end.

`CPlane::PreRender` (6c94a0) had #2371's ten unused locals. Ten used locals took their place with the same bytes:
`wheelRatio`, `fPitch`, `fPropStep`, `nModelIndex`, `fGearDownLiftMult`, `fThrottle`, `fUpSpeed`, `fAbsDotProd`,
`fStreakAlpha` and `nStreakId`. For example `float fThrottle = m_fThrottleControl + 1.0f;` (Planes.cpp:1285) and
`uint32 nStreakId = (uint32)this;` ahead of `RegisterStreak` (Planes.cpp:1476-1477). They number the skirt
DotProducts' argument temporaries as the pad did (Planes.cpp:974-976). They were found in two rounds of five.
#2371 is closed. The same method paid `ApplyCollision` (3), `PickNextNodeRandomly` (5), `StartShake_Train` (1) and
`KillPedWithCar` (1) on unr's branch, but Almamu's fmb paid those four the same morning with named `const` locals
([11-24-0558](2026-11-24-0558-a-named-const-local-pays-a-pad-of-unused-locals-where-it-folds.md)), and main kept
fmb's text. Both are one symbol per unused local, which is why both work. Two passes paid the same tags at once, so
aud43's rule is to check Almamu's open pull requests for an issue's number, not only the claims on #3403, before
paying it.

**Where it falls short.** `CBike::ProcessControl` (#2345) needs 8. Only 3 used candidates were neutral
(`bMapCouldMoveInThisArea`, `bDoExtraAirResistanceForPlayer`, `fWheelPitchAnglesStep2`) and 13 others changed bytes.
fmb's #4056 paid it with eight named `const` locals instead (11-24-0558 above). Heli.cpp's five incremented locals
(#2518) are statements in the IL, not just symbols. Some of the probes that number C2 temporaries (#2116, #2721,
#2730, #2739, #2751) are dead blocks. unr tried neither. pad2 (#4067) took them on next: one compare-shaped bool paid
Heli's five, and two and four used locals paid #2116's dead temporary and #2739's dead calls. #2721 and #2751 didn't
give way
([11-24-0813, incremented pads and dead temporaries](2026-11-24-0813-an-incremented-local-pad-can-yield-to-one-used-bool-holding-a-compare-and-a-dead-temporary-or-dead-calls-to-a-few-used-locals.md)).
unr's kit is `~/.cache/gtasa-pc/fm/unr/kit/`: `padpay.py` runs the single and combined tests, `gen.py` proposes
candidates (a tested call to a bool local, `x op= expr` to a float local), and the inventory of all 63 live tag sites
is `fm/unr-result.txt`.

**Correction (aud44, #4070): same bytes doesn't make a payment honest.** The rule above is the mechanism, not a licence
to untag. A pad paid with used locals stays untagged only when each local is something a person would write: it names a
value the code computes, it's used where that expression was, it has the natural type, and ideally it's a DWARF or
Android local. aud43 judged Planes' ten readable: each is used exactly where its expression was. Many used-once locals
that the DWARF lacks, with a note saying the count is the mechanism, are still a pad and keep the FAKEMATCH tag. pad2
(#4067) paid #2101 with 21 such locals in `CTrain::DoTrainGenerationAndRemoval` and #2104 with 11 in
`CCarCtrl::PickNextNodeToFollowPath`, and aud44 put both tags back in #4070 ([11-24-0813, a used-local
payment](2026-11-24-0813-a-used-local-payment-is-still-a-pad-when-its-locals-are-there-only-to-be-counted-used-once-unknown-to-the-dwarf-and-noted-as-the-mechanism.md)).
