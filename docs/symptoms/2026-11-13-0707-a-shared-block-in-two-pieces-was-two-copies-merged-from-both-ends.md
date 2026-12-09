# A shared block in two pieces, each after a different branch, was two copies merged from both ends

Folded into docs/decompiling.md#the-block-layout on 2026-11-15.

Family: flow

**Symptom:** two branches of an if chain run the same code after their own, and the original has that code once but
split: its first instructions sit after one branch and its last ones after the other, with jumps both ways (the first
branch ends in `jmp` to the head, and the head jumps back for the rest). `CProjectileInfo::Update` (738b20): the
rockets' collision test starts at 7396bb, after the heat seeker's code, and its line-of-sight call is at 73904b, after
the plain rocket's. Written once after the chain behind a second test of the type, cl keeps the second test.

**Try:** write the block in both branches, as Android's source does. A block cl merged whole would sit in one place;
two pieces kept from different copies means the head was merged into one copy and the tail into the other
(**unconfirmed** here until ours merge: the `blocks` log's `merge` lines would show it). The copies only merge when
their instructions agree,
registers included, so while anything ahead of either copy still differs they stay apart and the draft gets longer
(0x74 bytes here): one copy coming out with the original's registers and the other a turn of `eax`, `ecx`, `edx` off
says the difference left is ahead of the second one. A flag in that function showed the same kind of evidence:
`mov byte [flag], 0` ... `jne skip; mov byte [flag], 1` is `if (cond) flag = true;`, where `flag = cond;` gives a
`sete` (Android's form of `bSuperMissiles`).
