# 2026-11-13: FAKEMATCH retries with the new rules, list A (fmx2)

**Done:** went through `nearmiss/fm-orderA.tsv` (34 issues), skipping units our open PRs touch (#2019, #2088, #2089,
#2090: Automobile, Camera, Heli, Physical, Vehicle, pickups, Coronas...), the issues #2019 references, RenderWare
(VC6, retried today by fmrw) and count-fragile 51b120. Eight closed:

- Explained by the asm, tag removed: #616 and #695 (a float select stored with `fstp` is a named float local; symptom
  0008), #713 (the col point's z is loaded before the call's result is tested, so the result was stored; symptom 0007),
  #1594 (`Total / TWOPI` grouped, as cl moves a constant factor of an ungrouped chain to the end; PC sets `*pInterPol`
  first; Android's factor and Sin forms otherwise).
- Android's text now matches: #1587 (`vec.MagnitudeSqr()` in AddBlood/AddWood, since #1998 made FxRandomRange a macro and
  took its inlined locals away), #949 (Android's Magnitude2DSqr/MagnitudeSqr and Magnitude2D/Magnitude once `Diff` is
  built in place in the loop, `CVector Diff = Coors - pos;`, #1929's class-local lever), #1696 (Android's
  `GetMatrix()` at all three matrix reads, the #1817 lever; m_pMat at any of them keeps the x term swapped).

**Tried, not fixed:** #1678 (the fog top local: the flags' clears follow statement order; count probes do nothing,
only `case3 = 0; fogTop = ...; case1 = case2 = 0;` matches), #831 and #1270 (dead-local counts; Android's text still 2
and 8 bytes; camera/entity position through GetMatrix().GetTranslate() at any subset of sites is 150-250 off), #769 (a
`CAnimBlock &` reference matches as well as the pointer local, the getter and the array don't), #1028 (`* -1.0f`
forms are 343+ bytes off).

**Learned:** cheap first passes still pay: Android's text after recent header/macro changes (#1587), building a
class-type local in place (#949), and Android's GetMatrix() at every subset of sites (#1696). The logging compiler hung
in Wine again (scratch units timed out); plain try-func was enough.
