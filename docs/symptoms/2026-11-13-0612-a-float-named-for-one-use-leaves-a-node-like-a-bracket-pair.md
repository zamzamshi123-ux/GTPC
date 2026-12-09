# A float named for one use leaves a scheduler node like a bracket pair, and an assigned vector temporary leaves two

Folded into docs/decompiling.md#the-scheduler on 2026-11-14.

Family: order

**Symptom:** a capped block (symptom 2026-11-13-0442) needs a few more or fewer nodes ahead of its region break, and
no natural bracket pair is left to add or remove.

**Try:** forms that pass the value through more or fewer forwarded copies. To count them, compile a scratch file with
one small function per form through `run-tool logging-cl.py ... /d2Fg<log>` and count the `sched node` lines holding
`#615` per function (helpers/rgn2/c615.py; the t61x.cpp files there hold these tests). Measured with cl 13 /O2:

| form | `#615`s |
|---|---|
| `gout = (ga + gb) * gc;` (bracket pair round float arithmetic) | 1 |
| `float t = ga + gb; gout = t * gc;` (named, used once) | 1 |
| the same with `t` declared first and assigned (`float t; t = ...`) | 1 |
| `float t = ga + gb; gout = t * gc; gout2 = t;` (used twice) | 0 |
| `float xy = DotProduct(a, b); gout = xy * ga;` | 2 (the bracketed return, and xy) |
| `fAngle = Dot(...); fAngle = (1.0f - fAngle) * 0.5f;` against the one-line form (ProcessAIHeli) | +1 |
| `v = a - b;` or `v = CVector(x, y, z);` into an existing vector (assigned temporary) | 2 (Y and Z) |
| `CVector v = a - b;` (initialised), or `v.x = ...; v.y = ...; v.z = ...;` | 0 |
| `RwV3d t = {x, y, z}; v = t;` (keeps a temporary and its copy, as `v = CVector(...)` does) | 0 |
| an inline helper taking its float by value / by `const float &` | 0 / 1 |
| `(float)(double expression)` | 1 per cast |
| `ga * 1.0f + gb`, `x / 2.0f` for `x * 0.5f`, `0.5` for `0.5f` | 0 |

So the dropped copies of symptom 0442 are any value cl forwards from where the source names or returns it to its one
use. Named single-use values add no new temporary symbols the way brackets do, but they do add a named local. In
sub_45d060 the aggregate form drops exactly the two nodes that were measured, with the same instructions, and still
doesn't match: the order needs other priorities in the next region too. **Unconfirmed** whether other kinds of node
exist besides `#615`. `#705` is a region's exit node, and `#665`/`#683` turned up only outside capped regions.
