# 2026-11-15: asm5, the goto lever tried on two more drafts (notes only)

**Done.** After #2693 (two drafts matched by gotos: a case's jump ahead of a label's list, and returns that leave a
local's blocks unreferenced), the same lever on two register drafts, notes added to each comment, code unchanged:

- 6513a0 `CTaskUtilityLineUpPedWithCar::ProcessPed`: sharing the two `vecOffset.z = ...` copies with a goto gives
  dupetail's +1 for pAnim and the colouring moves most of the way (74 masked instructions to 21 with stack offsets
  masked). It costs vecOffset one frame reference (36 to 35), which breaks the four-way key tie at 3000 the original's
  slots need, and a register pair after the rewritten bytes still differs. The next try is a form that shares the
  copies' colour effect without losing vecOffset's reference.
- 60dc50 `CPlayerPed::FindWeaponLockOnTarget`: four tail shares by goto, none better than the 20 masked it's at.

**Learned:** the frame list counts references at the same point the allocator does, so a goto that merges two copies
for the colouring also takes their references out of the frame sort. A tie the frame needs can be lost that way.
