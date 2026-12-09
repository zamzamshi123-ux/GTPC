# 2026-11-18: hd29, 6513a0: the water pointer alone (notes only)

**Done:** CTaskUtilityLineUpPedWithCar::ProcessPed (6513a0, #256) is still a draft, 1 instruction off (rank-drafts
1/1). I took hd25's two leads on a middle base, hd16's gravity form with Android's plain water getter. The
measurements are in the draft's notes.

**Learned:**
- On that base (10/3), pAnim is 31 against tv1778's 30. hd25's lead (b) is already met there, so only the water
  pointer ($T, 9) has to reach 13. Its only diff is the call arm's registers. The water block itself is the
  original's, and that includes GetRight's null arm with its immediate z store.
- In the original, the block with the virtual call and `fsubr [edi + 8]` (6519b0) is GetRight's join. The null arm
  falls into it and the non-null arm jumps back to it.
- Lead (a) didn't work. These were all worse, and none moved the water pointer: the water block written in both
  arms of the road-height select (227), the m_fGroundZCoord store in both arms of the height test (165), and
  fMinHeight written into the test (143).
- The forms that raise the water pointer change code: the z in a statement of its own (14) and the sum split (16).
  The codeless operand orders leave it at 9.

**Decided:** notes only. Nothing is invented, so there's nothing to tag.

**Next:** the water pointer needs +4 in a block it's referenced in, or one live-through block fewer, with no code.
The GetRight select's two arms are the blocks it lives through.
