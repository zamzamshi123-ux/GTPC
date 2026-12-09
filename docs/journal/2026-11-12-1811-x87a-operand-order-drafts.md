# 2026-11-12: #2054's x87 operand-order rule on the drafts (x87a)

**Done:** re-checked the six drafts #2054 named against its rule (operand kinds first, then the operand first referenced
later loads first), then scanned every draft in nearmiss/abs-gaps.txt up to 200 normalised instructions for swapped
commutative memory-operand pairs (`/home/owner/.cache/gtasa-pc/helpers/x87a/scan.py`).

**Learned:** only one of the six is the rule's case. FightHitCar (61d0b0) has a kind-impossible pair (a member through
two pointers loaded before a stack local); parentheses round that member put it first and the function matches
(FAKEMATCH #2055, symptom 2026-11-12-1811). IsApproachable (5ea220) has a stack-local pair whose order reference order
can't give (n is always referenced before w), so it stays with the count effects. RenderHeatHaze's pair is against
cl's own common-subexpression temporary, CreateRoadsignAtomicA's operands are both on the x87 stack, and Service and
AddAudioEvent aren't operand swaps (a compare from memory and a store's schedule). The scan found few other memory
pairs: Frontend 5773d0 (two members of `this`), Planes 6c94a0 (pointer pairs), WeaponEffects 742cf0 (a global or
constant against a stack local), all claimed in the last six hours, and register-stack pairs like script11's ADD_STUNT_JUMP
(472310, 2 bytes), which the memory-operand rule doesn't cover.

**Decided:** FightHitCar accepted with the brackets and a FAKEMATCH issue; notes added to the other five drafts.

**Next:** the bracket effect is a probe for any draft where the original loads a two-level member first; 5773d0's
`this` members and 6c94a0's pointer pairs once they're free; a rule for operands already on the x87 stack.
