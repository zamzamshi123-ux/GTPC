# An integer compare's load order follows a CSE'd address temporary's rank

Folded into docs/decompiling.md#operand-order on 2026-11-14.

Family: order

**Symptom:** `if (m_member >= CLASS::GLOBAL)` (two 16-bit loads, `movzx`/`movsx`, then `cmp`) loads the global first
where the original loads the member first, even though the same test elsewhere in the file loads the member first and
the scheduler log shows the two loads tied (same priority, first in the block wins). It happens when the member was read
earlier in the function (after a call, so not reused): cl keeps `this + offset` in a CSE temporary and the compare reads
`(cvt [tvN+0])`. The compare isn't logged as a `commute` line, but its operands are evaluated higher rank first, with the
same ranks: `(cvt [tvN+0])` ranks `(N mod 4)*4000h + 24h`, `(cvt GLOBAL$k)` ranks `32k + 1ch`, and a plain member read
`(cvt [(add _this #off)+0])` ranks 103.xxxx (always first). So at `N mod 4 = 0` the global goes first. In a probe file,
`Rot(hyd * 1.5f); if (hyd >= LIM) ...` loads LIM first, and without the earlier `hyd` read it loads hyd first.

**Try:** move the temporary's number off 0 mod 4: one more C2 temporary in any earlier statement does it (a float
bracket, a single-use float local), and the commute line of the earlier read (`mul (cvt [tv2168$2168+0]) ...`) shows the
number. CPlane::PreRender (6c94a0) matched this way (tv2168 -> tv2169); unused locals move tv numbers by 32, so they
can't.
