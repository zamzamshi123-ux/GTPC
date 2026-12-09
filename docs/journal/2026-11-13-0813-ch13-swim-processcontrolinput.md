# 2026-11-13: CTaskSimpleSwim::ProcessControlInput matches (ch13)

**Done** (#264, Game/Task/TaskPlayer.cpp): `CTaskSimpleSwim::ProcessControlInput` (688a90, 2992 bytes) matches. It
was 0x18 bytes short with pPlayerPed and pPad swapped from the start.

**Learned:** read against the asm statement by statement, four statements weren't the draft's (or Android's):

- the underwater torso pitch assigns its clamp to `fTorsoPitchAdd` before the product
  (docs/symptoms/2026-11-13-0813-a-clamp-left-under-a-product-and-popped-after-was-assigned-to-its-local.md);
- both acceleration limits of the move blend ratio are an if and else that each store to the player's data
  (docs/symptoms/2026-11-13-0813-a-limit-stored-in-both-arms-keeps-the-limited-float-in-memory.md). This was the
  register swap and all of the x87 differences: 1129 bytes to 15;
- the ratio's fall-off is `MAX(0.0f, ...)`;
- a forbidden direction zeroes `moveBlendRatio` before the stick vector (the stores' order).

What was left was the 2-player forward dot product summing y, x, z for y, z, x: the same count as
`PlayerControlFighter`'s (docs/symptoms/2026-11-13-0807-...). From the commute line's hashes the numbers ahead of it
had to be 4 or 5 lower (or 3 or 4 higher), and the function's first four `GetPlayerData()` are ahead of it: read
directly, the first four, the first five or all fourteen match; the first one, two or three don't, nor the ten after
them alone.

**Decided:** all fourteen read `pPlayerPed->m_pPlayerData` directly, which needs `friend class CTaskSimpleSwim;` in
CPed (Ped.h), beside the friend lines already there. The full build matches with it, so no pad flips. No FAKEMATCH
tags: the four statements are the asm's, and the direct read is as natural as the getter (the PR says where it differs
from Android).

**Next:** #264's other drafts (`ProcessPlayerWeapon` is rewritten).
