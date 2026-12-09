# 2026-11-18: hd40, 6513a0: no natural integer-class store (notes only)

**Done:** `CTaskUtilityLineUpPedWithCar::ProcessPed` (6513a0, #256) is still a draft, 1 instruction off. hd38 found
that an integer store of a float's bytes gives a block a range with the same code. I listed the float stores in each
block where the water pointer, the gravity pointer and pAnim need points. Then I tried the natural spellings that could
make one integer-class (struct copies, memset, named copies, other literals) and checked libGTASA's DWARF for integer
or union types.

**Learned:**
- Neither the water pointer's blocks nor the gravity pointer's have a float store to retype. GetRight's null-arm
  `mov [esp + 28h], 0` is in a block the water pointer lives through, so making it integer-class would cost a point.
- Taking GetRight's z out ahead of fMinHeight removes the water pointer's -3 (9 -> 12), but the code changes.
- `memset(&fZBlend, 0, 4)` in CRAWLOUT is integer-class like the cast (pAnim 34). With the other two forced it's 7
  lines off, where the cast gives 0. Other literals and chained stores change nothing.
- The DWARF has no integer or union where these floats are stored, and no inlined CVector constructor or copy.

**Decided:** notes only. No natural form reaches any of the three.

**Next:** the water pointer still needs a block shape the plain source doesn't give. The exception state's route needs
four ranges in the Slerp macro's blocks, which are the SDK's text.
