# 2026-11-15: the four unclaimed RenderWare world drafts (rwworld)

**Done:** 75b780 RpTriStripMeshTunnel MATCHES (69 instructions off rpworld.lib's bameshop.obj, 21 masked, to 0;
try-func matches against the exe, every other function of bameshop.c unchanged against the SDK object). The SDK
object's layout read directly: a found tunnel re-tests the list end, the walk's natural exit skips that re-test, the
found arm (complement, length = 0, numTunnels++) is laid out last and jumps to the pass's top. That is an endless
loop whose list walk breaks on success, then `if (curr == end) { coefficient; maxLength++; numTunnels = 0; if
(coeff < minCoeff || maxLength >= lengthLimit) break; } else { complement }` (symptom 2026-11-15-0319). Steps: break +
`if (curr != end)` in the do-while 57; the endless loop 26; arms swapped (update first) 15; `maxLength++` ahead of
`numTunnels = 0` 0. Edges' if/else toggle is still needed (libGTASA's `!strip` toggle gives 72 with the new loop).

**Left, findings in each comment:**
- 74ca90 RpGeometryCreate (36, 2 masked): by the VC6 colour log, numVerts' range over the tests and sizes (prio -14)
  takes edx, the only register free; the original splits it (eax for the tests, memory after), so there a range in
  the texture-set blocks took edx: the constant 1 of `mov edx, 1; cmp edx, ebp`. Ours drops that constant's piece at
  weight <= 0 (all its uses there are against numTexCoordSets in ebp, cost 0).
- 763310 PlaneSectorStreamRead (71, 47 masked): 18 goto arrangements give 71/47 or 77/45 only (VC6 canonicalises
  the jump targets); an RWERROR per arm hoists the left arms' shared pushes but not the right ones.
- 759790 TriStripStripTris (432, 69 masked): VC6 hoists `preprocess ? 0 : 3` out of the pass loop into a slot; the
  SDK object computes it in ebp at the top of every pass. A default-then-if form stays in the loop with the SDK's
  zero in ecx (176 unmasked) but isn't if-converted (91 masked).

Tools: build/rw/ in .wt/rwworld (tv.py and vc.sh from ida/vc6r/kit pointed at this worktree; vrun.py runs a list of
substitution variants serially and prints full and masked diffs vs the SDK object; psgen.py generates
PlaneSectorStreamRead's goto arrangements; allf.sh compares every function of two objects against the SDK object).
