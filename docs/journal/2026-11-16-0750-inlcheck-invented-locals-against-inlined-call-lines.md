# 2026-11-16: inlcheck, invented locals checked against libGTASA's inlined-call lines

**Done:** ran #2804's check over every matched game function with a libGTASA copy (outside Automobile.cpp, Camera.cpp and
carctrl.cpp). The check: when a named local of ours holds an inlined call's result and neither Android's text nor the
DWARF has it, the call's `DW_AT_call_line` says where the original wrote the expression. On the user's line, it was
passed straight. On a line of its own, the original had a local there too, usually one the DWARF names differently.

Of 8,563 functions, 1,306 locals aren't in the DWARF by name. 247 of them aren't in Android's text either, have one or
two uses and a non-constant initialiser. 67 functions' DWARF inlines a call from the initialiser. Six functions changed,
and each still matches:

- `CPedGroupIntelligence::Process` (5fc4a0): pHighest and pCurrent are gone. GetBaseEvent is inlined twice on the
  else-if's own line (1573), so the code is Android's `else if (...->GetBaseEvent()->GetEventType() == ...)`.
- `CRenderer::ShouldModelBeStreamed` (554eb0): `pos` became the DWARF's distV. GetPosition is inlined on distV's line
  (2686) and `operator-=` on 2691, so the code is `CVector distV = pEntity->GetPosition(); ... distV -= posn;`.
- `DoRWStuffStartOfFrame_Horizon` (53d7a0): AspectRatio is gone. GetAspectRatio is inlined on CameraSize's line (1173).
- `CTimeCycle::CalcColoursForPoint` (5603d0): Minutes is gone. GetMinutesSinceMidnight is inlined on Angle's line
  (861), and Angle is in Android's block. The block moves the later static GreyValuesDuringDay's scope number in its
  decorated name (`?GB@` to `?GC@`), so its config/aliases row changed with it.
- `CRadar::Save` (5d5860): index is gone. GetJustIndex_NoFreeAssert is inlined on the store's line (3560).
- `CVehicle::SetRemap` (6d0c00): pModelInfo became Android's txdName. `CVehicle::UpdateTrailerLink` (6dfc50): fDistSq
  and fTimeStep are gone. Magnitude (not MagnitudeSqr) and Max are inlined on the `if`'s line (8836).

**Tagged (#2808):** DoTankDoomAiming's vecShot. The DWARF has only ShotLength, and Android's form is 1042 bytes off.
Also Horizon's ViewTan: libGTASA takes the tangent in ViewWindow's initialiser, before CalculateAspectRatio. PC takes it
after the call, so Android's form is 7 bytes off.

**Backed as they are:** about 30 locals are the DWARF's own local under another name, declared on the inlined call's
line (fRangeSqr, pBaseInfo in the eleven `Is*Model`s, pObjPool/nPoolSize, vCarUp...). Renaming them is text-only, so
it was left alone.

Every site and its verdict, plus the scan kit (batch.py, phase2.py, cmp2.py, vr.py), is in the fleet's
nearmiss/inlcheck.txt and helpers/inlcheck/. The two-use locals listed there weren't checked.
