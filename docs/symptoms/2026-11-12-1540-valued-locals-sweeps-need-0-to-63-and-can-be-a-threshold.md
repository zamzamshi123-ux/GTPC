# Valued-locals sweeps need 0 to 63 probes, and the count can be a threshold

Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.

Family: locals

**Symptom:** a float sum's terms, or a product's operands, come out in another order and no spelling of the expression
moves them: the valued-locals family of [2026-11-09-1505](2026-11-09-1505-the-x-term-swap-follows-the-functions-locals.md).
Probes of 1 to 8 dead locals are what's usually tried, and they can miss. `CCover::Update` (6997e0, #269) sums the
vehicle loop's `Magnitude()` y, z, x where the original sums x, y, z (6 bytes): with `int zzN = 0;` lines at the top of
its body it stays 6 bytes for 0 to 25 of them and matches for every count from 26 to 70. So there it's a threshold,
not a period. In cut-down copies the same probes give windows instead: `n.x * w.x + n.y * w.y + n.z * w.z` after a
`w.z = 0.0f; w.Normalise();` changes its term order at 18 to 23 probes, again at 50 to 55, and so on with a period of 32
(`int d = arr[k];` probes); with `= 0` probes the same copy's window came back after 32 in one shape and not within 70
in another.

What counts, measured in those copies: locals that get a value, dead ones too when they come before the expression (dead
ones after it don't, used ones count wherever they are); not declared-only locals, local struct types or calls; a
`float q = DotProduct(a, b);` counts as one, so the inline's parameters don't. File-level declarations don't count
(seven `extern`s ahead of the file move the listing's `_w$312` to `_w$319` but not the order), which is why 0 to 63
declarations ahead of the file never moved CCover::Update. A `CVector q(...)` local reshapes the windows rather than
shifting them. Integer operand order doesn't follow the count: 0 to 40 probes leave `CPlayerPed::ProcessAnimGroups`'s
lea (6098f0), `CTaskComplexFollowNodeRoute::CalcGoToTaskType`'s lea (66ebe0), the jump `CPedGroupIntelligence::Process`
(5fc4a0) doesn't thread, and `CPedGeometryAnalyser::GetIsLineOfSightClear`'s dot products (5f5a30, 0 to 63) as they were.

**Try:** sweep the whole range before ruling the count out: insert N `int zzN = 0;` lines at the top of the body for N
from 0 to 63, one `try-func.py --flags /DNONMATCHING` each, and read where it matches. A window says the original has
that many more (or, modulo the period, fewer) valued locals; a threshold like CCover::Update's says it has at least that
many more somewhere in the function, so look for whole inlines or blocks of locals the draft writes differently (its
hand-written `CPtrListDoubleLink::Add`, say), not for one local. The probes themselves are a FAKEMATCH, so CCover::Update
stays a draft until the natural source of those 26 is found.
