# 2026-11-15: cl 13's jump threading read in C2; CAEPedAudioEntity::Service matches (thread)

**Done:** read C2's `retarget known` (107043ad, with its helpers 10704508 and 107088de, all called from the global
optimiser 10734d48) in an IDA copy, and hooked it into the logging compiler to print each decision's two condition
codes. Checked on 30 tiny clamp and retest spellings. With the rule, `CAEPedAudioEntity::Service` (4e2ee0) matches:
its four later clamps' retest is spelled `!(1.0f < x) == 0 ? 1.0f : x`, and the bike's value is
`(fForwardSpeed - 0.0f)` with no `/ 1.0f`. Both parts are tagged FAKEMATCH #2678. The other drafts whose notes mention
threading, retarget or jnp (45d760, 46b460, 612f90, 627600, 72cae0, 738b20) aren't blocked by this rule. Their open
gaps are operand order, if-conversion, cross-jump list order, sunk regions and registers.

**Learned:** the threading rule is in docs/symptoms/2026-11-15-2040-*. The order: first a pass over the blocks from
LAST to first that only compares conditions, then two forward passes (first to last) that also fold constants after
each block's constant propagation. Each pass takes a block's successors in their edge-list order. A float test is
threaded into a later one only when both jumps have the same IL condition code, and the inverse is refused. `/ 1.0f`
never changed the later clamps (symptom 1636 corrected).

**Next:** in MIN/MAX's case, the path through `0.0 <= x` also skips the retest. That isn't the relational rule (the
predecessor's compare differs), and it isn't read yet: it happens only when the retest's compare is identical and
has code 6.
