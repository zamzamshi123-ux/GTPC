# A store beside a flag the optimiser threads keeps that copy of a shared tail

Folded into docs/decompiling.md#the-block-layout on 2026-11-14.

Family: flow

**Symptom:** two arms of a chain end in the same store (`m_nAnimId = ANIM_STD_NUM;`), and one of them sits beside a
flag that a later `if (!flag)` tests (`m_nAnimId = ANIM_STD_NUM; bSkipAnim = true;`). The original keeps the FIRST arm's
copy and the flag's path jumps back up to it; cl keeps the flag's copy and the first arm jumps forward. Everything else
is the same. Seen in `CEventDamage::ComputeDamageAnim` (4b3fc0): the block-layout log showed `merge tail n=1 lines
1799-1799 at@1802 -> L42932@1810 kept jmp@1817`. The optimiser threads the flag's constant past its test (`retarget
known`), so the flag path's jump to the end of the chain is made after the front end's jumps and goes to the front of
the end label's list: cross-jumping keeps the first of a pair in that list, here the flag's copy.

**Try:** let the flag's arm only set the flag, and make the store the then-arm of the test: `if (bSkipAnim) m_nAnimId
= ANIM_STD_NUM; else { ... }`. Then the store's copy is the newer one and goes (`merge tail n=1 lines 1815-1815 ...
kept jmp@1802`), and 4b3fc0 matched. tiny7 had tried the flag turned round, `== false`, the flag set before the
store and the other arm's test turned round: none move the jump list. When a flag is threaded, read the `retarget known`
lines and put the duplicated statement on the side of the test the optimiser doesn't make a new jump for.
