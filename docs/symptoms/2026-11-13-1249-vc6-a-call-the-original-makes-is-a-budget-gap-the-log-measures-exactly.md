# VC6: a call the original makes where VC6 inlines is a budget gap the log measures to the unit

Folded into docs/decompiling.md#vc6s-inliner on 2026-11-14.

Family: calls

**Symptom:** a RenderWare draft has every call of the original but for one or two that VC6 inlines and the original
calls (or the other way round), usually late calls of a function whose callees are inlined helpers. `callcmp.py` over
the drafts lists them as `ORIG_CALLS`/`COUNT` (RpClumpStreamRead 74b420: one `GeometryListDeinitialize` of three inside
the inlined `GeometryListStreamRead`; RpTriStripMeshTunnel 75b780: `_rpTriStripTunnelEdges`; TextureDefaultRead 7f40f0,
fixed by tri4's 2026-11-13-1230 symptom).

**Try:** read the `caller`/`call` lines (docs/decompiling.md#vc6s-inliner) and write the original's verdicts as
inequalities on the sizes: a callee over 40 is inlined if its size fits what's left, the calls in an inlined callee get
(what the caller has left - the callee's size) / `left`, and each inlined callee's size comes off. That gives the exact
gap and where it can be, and the thresholds held to the unit when probed: for TextureDefaultRead, the inlined
TextureDefaultNormalRead needs 480 or more (463 in the hand-written form); 482 gives the original's call and 478 doesn't.
RpClumpStreamRead's inlined GeometryListStreamRead gets (1984 - 3 * 191 - 312) / 13 = 84 for its calls, 3 short of the
first `GeometryListDeinitialize` (87): with RpClumpStreamRead 16 bigger (1012), all 16 of its calls get the original's
verdicts. Explicit comparisons (`== NULL`, `!= 0`, +2 each) and `do { } while (0)` round a macro's body (+5 a use) are
cheap probes for the count, but first look for a form with evidence behind it (Android's macro with its DWARF block
locals closed TextureDefaultRead's gap, 2026-11-13-1230-*), and say in the comment what the log showed if none fits.
