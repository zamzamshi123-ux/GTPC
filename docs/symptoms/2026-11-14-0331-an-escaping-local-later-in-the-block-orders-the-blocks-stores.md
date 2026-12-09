# An escaping local declared later in a block orders that block's earlier stores

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.

Family: locals

**Symptom:** a vector copied member by member into a local where the original stores each member before it loads the
next (`mov edx, [eax+4]; mov [esp+20h], edx; mov eax, [eax+8]`), and cl 13 hoists the next load above the store; or an
argument `push` scheduled ahead of a temporary's last store where the original has it after. The local being copied
into doesn't escape, so the fix of 2026-11-13-1717 (make the copy's target escape) means bending the source.

**Try:** look for a local of the enclosing block whose address escapes, declared after the copy. The DWARF's lexical
blocks say which block each local is in: Android's source sometimes adds braces the original didn't have. In
`FireOneInstantHitRound` (73af00) the DWARF puts `vBulletPath` (`*pEndCoors - *pStartCoors`, then `Normalise()`) and
`fDotP` in the `if (pHitEntity)` block itself, the block holding the ped and vehicle branches; Android's source has them
in a block of their own after those branches. With the extra braces the ped's position copy (`CVector vecTarget =
pHitPed->GetPosition();`, two blocks further in) loads z before it stores y, and InflictDamage's `push ecx` comes before
its vector's z store: 20 bytes differ. Without them, it matches, frame (0x44) and all. An escaping local is live with
everything in its block (docs/decompiling.md#the-stack-frame), and that seems to be what orders the stores of locals in
blocks nested inside it, even ones written before its declaration.
