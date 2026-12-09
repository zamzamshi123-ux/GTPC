# 2026-11-17: s1c, 6513a0's scratch turn is the returned vector's copy

**Done:** CTaskUtilityLineUpPedWithCar::ProcessPed (6513a0) is unchanged (54 in the `try-func --diff` sequence count),
notes only. scratch13's rothook replay over both copy forms gives the exact requirement for the scratch registers
around the two GetPositionToOpenCarDoor calls.

**Learned:** the local assigner walks the `m_nZFlag == 2` arm's copy of the returned vector before the call arm. The
fields form makes that copy three round-robin turns (ecx, edx, eax). Android's `= vecOffset` makes it one: x and y are
coloured pieces of vecOffset's fields, and z is a scratch pick in eax. Either way the pointer ends at ecx where the
original's fXBlend load needs eax. A three-turn copy can't be the original's, because the call arm's copy (the one
cross-jumping keeps) would then start at edx. So the original colours all three field pieces. Ours drops z's piece:
it has weight 0 against x's and y's 2, and it goes to memory although it prefers eax. None of these moved that weight:
the copy forms, vecRoadHeight's scope, the arm order or a ?:, or probing away z's later uses. x and y get their weight
from the water block's reads.

**Next:** make z's piece weigh at least 1 while keeping Android's copy, then add the frame reference. The kit is
helpers/s1c/ (x.py runs try-func plus the frame, priority and field-piece colours in about 10 s; rot.py runs the
rothook replay and restores the logging C2).
