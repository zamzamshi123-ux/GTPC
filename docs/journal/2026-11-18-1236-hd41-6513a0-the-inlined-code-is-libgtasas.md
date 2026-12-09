# 2026-11-18: hd41, 6513a0: the inlined code is libGTASA's (notes only)

**Done:** `CTaskUtilityLineUpPedWithCar::ProcessPed` (6513a0, #256) is still a draft, 1 instruction off. I listed what
libGTASA's DWARF inlines into ProcessPed and compared it with what our draft inlines. I was looking for a game inline
(a CQuaternion method, CMatrix::SetRotate, a game macro) where ours expands an RW SDK macro. Then I compiled Android's
spellings of the SDK macros on the plain getters, with hd35's hooks and hd38's per-block log.

**Learned:**
- There's no such inline. Both slerps in libGTASA are lexical blocks with the SDK macro's locals (rSclFrom, rSclTo,
  and the sine macro's z, v and r). Both quaternion-to-matrix conversions have RtQuatConvertToMatrixMacro's rS, rV,
  square, rW and cross. RtQuatConvertFromMatrix and RtQuatSetupSlerpCache are calls. The other inlined subroutines are
  getters, CVector operators, CMatrix's constructor and `*=`, SetPosition and SetOrientation, the same as ours.
- Android's macro text differs from RW 3.6's in two ways: plain braces where 3.6 has `do ... while (0)`, and cross
  declared before rW. Neither changes anything: 67 lines either way, with the same priorities (water 9, gravity 12,
  pAnim 30, the exception state's 4 at 13 by the per-block sum).
- With code changes: the slerp's copies written member by member are 345 lines off. Android's direct
  `SetRotateZOnly(pPed->m_fCurrentHeading)` is 120, and the slerp given fFrac's expression is 248.

**Decided:** notes only. The inlined code isn't where the missing points are.

**Next:** the exception state's route still needs four ranges in the Slerp blocks, and the SDK's text is confirmed as
the original's there. That leaves the water pointer's block shape (hd38's and hd40's notes) as the open question.
