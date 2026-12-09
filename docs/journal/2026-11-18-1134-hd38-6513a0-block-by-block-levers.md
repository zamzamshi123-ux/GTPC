# 2026-11-18: hd38, 6513a0: block by block, the codeless levers (notes only)

**Done:** `CTaskUtilityLineUpPedWithCar::ProcessPed` (6513a0, #256) is still a draft, 1 instruction off. I took
Android's plain getters, listed what each block of the water pointer, the gravity pointer and pAnim names, and tried
the spellings that could add a constant or a memory local there with no code (hd35's hooks, hd37's sweep, about 30
forms). I also tried the exception state's route.

**Learned:**
- The water and gravity blocks have nothing to add. Each select arm is one address. The use blocks hold the
  pointer, the vehicle or vecOffset.z's piece, and x87 operands.
- Float constants never name a range, even when stored as an immediate. An integer store of the same bytes does:
  `*(int *)&fZBlend = 0;` in the CRAWLOUT case gives pAnim 30 -> 34 with the same code. With the water and gravity
  priorities forced, or the exception state's 4 forced to 9, that's 0 lines (symptom 2026-11-18-1027, extended).
- No change: integer copies, integer-sum addresses, `(&v.x)[2]`. The forms that do raise water or gravity (an int
  fOriginalHeight, a rebuilt vecOffset, position and GetRight in one if/else) change code. `*p->m_pMat` for
  GetMatrix() lowers the exception state's 4 by a point per site, but it changes the code too.

**Decided:** notes only. pAnim's lever is invented and useless without the other two.

**Next:** the water pointer's +4 is still the crux. It can't come from its own blocks, so either the original's IL
has another block shape there, or the exception state's 4 loses 4 points in the CMatrix or Slerp blocks.
