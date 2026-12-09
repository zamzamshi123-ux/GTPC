# 2026-11-18: hd42, 6513a0: the minimal forced sets (notes only)

**Done:** `CTaskUtilityLineUpPedWithCar::ProcessPed` (6513a0, #256) is still a draft, 1 instruction off. I turned
hd35's priority hook into a scripted search on Android's plain getters (67/64). A driver compiles with a forcing spec
in its own folder and environment and returns the raw and masked counts, so ten compiles run at once. Then I searched
every single change and every change on top of each partial fix, about 2,100 compiles in all.

**Learned:**
- No single change gives 0. Of the 63 first-colouring ranges at -8..+8 and every neighbour swap, only pAnim against
  tv1778 helps (17/8).
- With pAnim fixed, the only pair that gives 0 is the exception state's 4 (tv0, range 29) at 9 or less. With pAnim and
  the water pointer, either the gravity pointer up or the 4 at 12 gives 0. With pAnim and the gravity pointer, only
  the water pointer up or the 4 at 9 does.
- So the minimal sets are {pAnim, 4 at 9}, {pAnim, water, gravity} and {pAnim, water, 4 at 12}. All of them say
  the 4 must be coloured after both `$T` pointers. No other range can stand in for any of them.
- The 4's points come from the GETOUT branch's two big blocks (+7 each, 7 ranges). A const reference to the car's
  matrix, fTimeStep read first and `*p->m_pMat` for both matrices don't take them away without changing code.

**Decided:** notes only. The search closes the question of a cheaper route through another range. What's left is a
source that takes 4 points off the exception state, or gives both pointers theirs, plus pAnim's tie.

**Next:** a source for the GETOUT blocks with fewer integer ranges at the 4's references, checked with hd42's
`probe.py`. It reports the count and the priorities of the ranges that matter for any list of replacements.
