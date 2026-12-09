# 2026-11-18: hd34, 6513a0: the gravity arm under VC10 (notes only)

**Done:** `CTaskUtilityLineUpPedWithCar::ProcessPed` (6513a0, #256) is still a draft, 1 instruction off. Following
hd33, I compiled the gravity block's else arm with VC10 in about twenty spellings and compared each with Steam's
677940, stack offsets masked. Then I built the most Steam-backed text: Android's plain water getter, Steam's case
order, one PULLOUT/CLOSE_OUTSIDE arm. I ranked it under cl 13 with each gravity form and logged its priorities. The
draft's notes have the numbers.

**Learned:**
- Android's plain getter stays 11 lines off in every form that keeps the load after the speed store. VC10 copies the
  load into both arms of the getter there (symptom 2026-11-18-0835).
- hd16's pPos select moved ahead of the speed store is 2 lines off Steam: only the store's place differs. It brings
  the whole function from 365 to 298 lines off (274 on the Steam-backed base), the closest any form has come.
- Steam's own order (default address, store, null test) is what the draft's form gives. But VC10 then keeps pPed in
  edi after the block (25 lines in the arm, 562 in all).
- Under cl 13 the pre-store select is 5/3 on the draft and 52/5 on the Steam-backed base. The compact exe tests
  m_pMat before the store, which is the draft's order. So no gravity form fits both exes.
- On the Steam-backed base (49/3) the water pointer is still 9 with every gravity form, and fXBlend's slot moves with
  the merged arm, as hd16's s1 note found.

**Decided:** notes only. Every form Steam prefers here is as invented as pPos, and none is closer under cl 13. Steam's
case order and merged arm stay out, as together they take cl 13 from 1/1 to 43/1 by the frame.

**Next:** the same two no-code needs as before, on the Steam-backed base: fXBlend's one more frame reference, and the
water pointer's 4 priority points from outside the water block.
