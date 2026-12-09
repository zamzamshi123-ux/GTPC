# A header inline's copy moves only with its body's parse place or a hold, and a precompiled getter holds an in-class caller only below a small IL gap, so handy and script12 have no source form

Family: calls

**Symptom:** one header inline's copy sits elsewhere in the original's run than in ours, and no caller, include line or
definition order of the unit seems to move it. The two cases left on main are handy's GETANIMHIERARCHYFROMATOMIC
(734a10 in the original, between cbsCalcMeanBSphereCenterCB 734970 and GetSkinHierarchy 734a20; 938 image bytes on
40e36f73d) and script12's CCamera::IsCamTrackScriptRunning and IsCamMoveScriptRunning (474870, 4748a0; 926 bytes).
[11-27-0958](2026-11-27-0958-cl-13-writes-an-inlines-copy-where-its-body-is-parsed-so-definition-order-decides-and-every-called-inline-gets-one.md)
says a copy is written where its body is parsed; this is what else can move it.

**Try:** hdi's rules (#3750 [7259109766](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7259109766);
zsrv's scratch `fm/hdi/r9/t`, real cl 13 with `/O2 /Gy /GX /MT /J`, `kit/bb.sh`, and `kit/bbp.sh` for a real `/Yc` +
`/Yu`):

- **HD1, no `.pch`** (h1-h6): the copy is written at its body's parse place. A caller doesn't move it; a call ahead of
  the body makes the caller wait and leaves the copy (h4); a declaration-only header with the body later in the `.cpp`
  puts the copy at the body (h3); a second inclusion of a guarded part puts it at the second place (h5). The only other
  mover is a **hold of the inline itself**: then it heads the later pass, ahead of every held own function, never
  between two pass-1 functions. h2, a header `inline Hi *GETA(At *a) { return g(a); }` and the unit
  `void f1(){} void f2(){ext3();} Hi *g(At*a){return ext1(a);} ... Hi *f5(At *a){ return GETA(a); }`, gives
  `GETB f1 f2 g s1 f3 f4 | GETA f5`; h6 (GETA inlines a header inline defined after it) the same.
- **HD2, with the `.pch`** (`t/p/u1`, `u2`): `pch.h` holds `class CTimer { static unsigned ms; static unsigned Get() {
  return ms; } };`, `cam.h` holds `class CCam2 { float end1, end2; bool b1, b2, b3; bool Track() { return CTimer::Get()
  <= end1; } bool Move() {...end2;} void P1(bool s) { b1 = s; } void P2(bool s) { b2 = s; } };`, and the unit includes
  cam.h, with f1 calling P1/P2 and f3 calling Track/Move. With nothing parsed ahead of cam.h (u1) it gives
  `P1 P2 f1 f2 | Get Track Move f3`, script12's original shape. With 8 small inline bodies ahead of cam.h (u2) it gives
  `Get Track Move P1 P2 f1 f2 f3`, ours. So an in-class body calling a precompiled getter is held only while almost no
  IL is parsed ahead of its header: the offset gap of
  [11-26-1812](2026-11-26-1812-a-header-inline-waits-on-a-precompiled-one-by-the-units-il-offset-gap-not-because-its-header-is-the-first-with-bodies-so-measure-the-gap-before-moving-an-include.md),
  nothing else.
- **HD3, a precompiled header inline** interleaves with own functions by its `.pch` offset against theirs: handy.h right
  after Timer.h in a copy of precompiled.h puts GETANIM among the first own functions, ahead of Get2DEffectAtomicCallback,
  but holds cbsCalcMeanBSphereCenterCB (CVector's `operator+=` is later in that `.pch`).

All three are rules sim3 already has (records at their keys, the P/F/S holds, later passes in key order), so the
predictor gain is 0; sim3 has handy and script12 at 0 against ours.

**Why handy has no source form.** By HD1 no `.pch`-free text with the backed headers puts GETANIM there: 2DEffect.h
includes handy.h (src/Game/Renderer/2DEffect.h:10; Android's has it at its :12), and Get2DEffectAtomicCallback (734860,
in place) needs 2DEffect.h, so handy.h's bodies (theirs, libGTASA's handy.h:125 for this one) are parsed ahead of it.
A held GETANIM would head the later pass, ahead of cbsCalcMeanBSphereRadiusCB (734ed0). So the original's copy is a
`.pch` record at an offset between CenterCB's and GetSkinHierarchy's, which in handy's own IL is a window of 612 bytes.
None of 7 handy-only `.pch` contents tried hits it (main plus handy.h first, after Timer.h or last; main plus handy,
KeyGen, TimeCycle and 2DEffect after Timer.h; maths plus handy.h, plus 2DEffect.h, plus the three): copies out
2/2/3/7/2/5/7, against 1 with no `.pch`. That leaves what the original's `.pch` for handy held, a work-package question.

**Measured, invented, for a ruling (hA,** `fm/hdi/r9/trial-hA.diff`**):** handy.h keeps
`inline RpHAnimHierarchy *GETANIMHIERARCHYFROMATOMIC(RpAtomic *);` and the body moves into handy.cpp right after
cbsCalcMeanBSphereCenterCB. On 40e36f73d: build `matches`, data-coverage 0x0, own 4 = 4, `.text` in place +811 bytes,
`.rdata` the same, copies 188 → 187, image 41,919 → 40,937 (-982; patched 40,373 → 39,391). It puts an inline outside
its header against libGTASA's handy.h:125, so it stays FAKEMATCH under 2026-11-24 if the user accepts it.

**Why script12 has no source form.** The original held IsCamTrack and IsCamMove: they come after `swap` (474850, a
template leaf at the end of pass 1, as in
[the template file](2026-11-29-1813-cl-13-writes-every-template-instance-at-the-units-end-and-its-later-passes-walk-held-own-functions-and-instances-in-one-key-order-so-games-run-reads-as-passes-pcs-bodies-cant-hold.md))
and ahead of the waiting `??_G` (4748d0). That's HD2's gap: the original's IsCamTrack sat below
CTimer::GetTimeInMilliseconds' `.pch` offset (0x465 in ours), where ours is at 0x4573, and Camera.h's own in-class
bodies ahead of it (src/Game/Core/Camera.h:813-814) are about 2.4 KB even if every other header were precompiled.
Out-of-class bodies at the end of script12.cpp come out in pass 1 ahead of `swap` (5 → 4, `swap` out instead), and at
the end of Camera.h nothing changes. The other side, swept in sim3 (`kit/tsweep.py`, 334 `/Yu` units): Timer.h's 21
records at every 6th of 348 places are all worse (+1 to +33), and script12's pair is fixed only from 0x4fdf on, at +21.
So Timer.h first is right for the game, and script12's original was compiled against a different `.pch` or much less
IL of its own, as fea's entry already suspected
([fea](../journal/2026-11-29-0545-fea-frontends-held-copies-gettimeinmilliseconds-ahead-of-controllerconfig-h-and-script12s-timer-h-gap.md)).
No invented form is worth a ruling: the best is 5 → 4.

**The lead that landed.** hdi's last line, that libGTASA's definition order might make handy's last five functions a
later pass, was hdl's #4378 (see
[the backed-order extension](2026-11-29-0628-a-cross-audit-of-the-other-fleets-merged-prs-runs-each-squash-against-its-parent-and-reads-a-fitted-order-against-libgtasas-definition-lines.md)).
