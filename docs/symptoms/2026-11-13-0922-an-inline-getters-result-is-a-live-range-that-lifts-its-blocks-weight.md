# An inline getter's result is a live range of its own, and lifts its block's weight in the allocator

Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.

Family: locals

**Symptom:** two registers swapped in a short run, with the same source as a function that matches. `CHud::DrawCrossHairs`
(58e020) has `DrawWeaponIcon`'s lines for the weapon's texture (`GetModelInfo(pWeaponInfo->m_modelId)`, `GetTxd(...)`),
but kept the model info in ecx and the txd index in eax where the original, and `DrawWeaponIcon`, have eax and ecx.

**Try:** compare the two functions' `node` lines. In `DrawWeaponIcon` the model id's temporary has `prio=32` and the txd
index's 28, so the id is coloured first and takes eax, the model info then prefers eax, and the index's pick shows
`eax=1` and goes to ecx. In `DrawCrossHairs` both were 28, the tie went to the index (the later one), and it took eax.
The id's 32 is two references in a block of weight 12 and one in a block of 8; in `DrawCrossHairs` the first block weighed
10 (`pWeaponInfo`, two references there, is `prio=20` against 24). What differed in that block was the argument of
`GetWeaponInfo`: `pPed->GetWeapon()->GetWeaponType()` in `DrawWeaponIcon`, `...->m_eWeaponType` in the draft. With the
getter the log has one more range in the block (`$T90258`, the getter's result, `prio=24`), the block weighs 12, the id
goes to 32, and the function matches. So a getter against a member read can show as nothing but a register swap further
down the same block; look for a range the matching neighbour's log has and the draft's lacks.
