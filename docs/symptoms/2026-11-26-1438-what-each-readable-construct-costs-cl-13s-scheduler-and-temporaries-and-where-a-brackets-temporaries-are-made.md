# What each readable construct costs cl 13's scheduler and temporaries, and where a bracket's temporaries are made

Family: order

**Symptom:** a cl 13 function needs a temporary numbered higher or lower (a late temporary's rank against a local, or a
pool opened in a window), and the question is which readable construct pays exactly that. Round 4b's VC6 node costs
([11-26-1001](2026-11-26-1001-vc6-a-named-copy-of-a-value-changed-in-place-moves-colour-priorities-the-x87-home-is-a-stack-slot-decision-and-locals-have-scheduler-node-costs.md))
are VC6's.

**Try:** use sch's cl 13 table (toy units under the game's flags with c2b2's pool hooks, `fm/sch4/kit/tv2.py`). The
numbers are deltas against the plain form: scheduler nodes, paren pseudo-nodes (#615), c0 (early temporaries made), c1
(the locals class) and late temporaries (k15).

| construct | nodes | paren | c0 | c1 | late | code |
|---|---|---|---|---|---|---|
| single pair round a product | +1 | +1 | +1.5 | 0 | +1 | same (alone in a sum it often moves the commute) |
| single pair grouping a sum's first two terms | +1 | +1 | +2 | 0 | +1 | same |
| whole right-hand-side pair | +1 | +1 | +2 | 0 | +1 | same |
| leaf pair round a member read `(p->m)` | +1 | +1 | +1 | 0 | 0 | same (round an inline accessor's member: +1 late) |
| pair round an inline call's result `(DotProduct(..))` | +1 | +1 | +2 | 0 | +1 | same |
| pair round a negation, `(-(x)) / z` | +1 | +1 | +1 | 0 | +1 | changes (constant order) |
| four pairs nested on one subexpression | +4 | +4 | +8 | 0 | +4 | same |
| pair round a CVector-typed expression | 0 | 0 | 0 | 0 | 0 | same |
| `(float)` cast of float arithmetic | +1 | +1 | +1 | 0 | +1 | same as a named single-use sub-result |
| named single-use float sub-result, `a = x*y; a + ..` | +1 | +1 | +4 | +1 | +1 | same |
| named float for a member read | 0 | 0 | +4 | +1 | +1 | same (cl 13 doesn't hoist it) |
| named local for a whole sum, `-d / z` | +1 | 0 | +2 | +1 | -1 | changes in the toy |
| named local for a repeated subexpression | -1 | -2 | -5 | +1 | 0 | changes (the repeat wasn't merged) |
| pointer or reference local to a member | 0 | 0 | 0 | +1 | +27 | same (one late pool) |
| `a += b` against `a = b + a` or `a = a + b` | 0 | 0 | 0 | 0 | 0 | identical |
| `operator*=(float)` against `.x/.y/.z *=` written out | 0 | 0 | -4 | +2 | +8 | changes in the toy (neutral in FlyingControl, #4166) |
| temporary CVector `d = a - b` against member sums | +3 | -1 | +7 | +11 | +1 | changes |
| statement split, `z = sum; z = -z / n` | -1 | -1 | -3 | 0 | +7 | same in the toy, changes in Shadows' loop |
| one reused local split into two named ones | 0 | 0 | 0 | +1 | +7 | changes in the toy (neutral in FlyingControl) |

- **Multipliers.** A pair inside a loop cl 13 unrolls counts once per copy. In CastShadowEntityXY's plane-z loop that is
  x5 nodes and c0 and about x10 late, so +52 late per pair. A pair in a loop that isn't unrolled is +1 node and about +8
  late in that function.
- **Every pair in a block is a node ahead of that block's later 82-node cuts.** In 7086b0's world-transform loop most
  subsets of its six readable pairs change the code. Only `{x: sum, second product; y: the same}` and all six keep it.
- **A bracket's early temporaries are made at the pair's own place in the early walk.** The pool hook's line field
  shows it: pairs ahead of a split member's pool shift it by 32, pairs behind it don't. So brackets can pay only a pool
  that must open at their own place.

Applied (sch, #4192, which closed #2735): CastShadowEntityXY's tagged nest `(((-((x*nx + y*ny - N)) / nz)))` was +20
paren nodes (4 pairs x 5 copies), +20 c0 (one early pool, late start 3424 to 3456) and +208 late, and it took the bunch
loop's `C * 12` temporary from tv8207 to tv8447. That temporary must rank above pOurBunch (508 x 32 = 0x3f80), so it
needs a number from 8447 to 9215. Single pairs on each product, the two-product sum and the whole right-hand side, with
the world transform's six product and sum pairs, give tv8491 and match (main's Shadows.cpp:1735-1739 and the transform
after it). Only 2 of 96 combinations match. Any plane-z subset without the whole-RHS pair, or without all three of its
other pairs, is 1 or 21 bytes off.

The same model blocks #2881 (FlyingControl). Its dead bDebug statement makes 33 c0 at relative lines 570-573, opening one
pool between the pool that holds vecAirSpeed.x and the one holding the plane's rudder arm x. Every readable bracket in the
body lands its c0 either ahead of vecAirSpeed's split (the damping products, `(t * Pow(...))`, the Dodo and plane
products: the pool opens too early) or behind the rudder arm's (`/ (CMaths::Sqrt(..))`: too late). The tag stays.

Kit: `fm/sch4/kit` (tv2.py, fv.py, tf.py, an.py, hk.py).
