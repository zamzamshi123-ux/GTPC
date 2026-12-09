# 2026-11-14: solo90, FAKEMATCH tags retried after today's header switches

**Done**
- Retried 57 of the 223 tagged sites without their workaround, each compared with `try-func.py` over its whole file (so the
  function's inlined copies in that file are compared too), on main after #2520 (GetPosition), #2502 (Camera.h), #2500
  (PedIntelligence.h), #2498's header additions and solo88's constant-fold finding.
- Two tags come off, both in Android's text:
  - `CTaskComplexWanderStandard::LookForChatPartners` (TaskGoTo.cpp, #1766): `vDiff.MagnitudeSqr() < ms_fChatRange *
    ms_fChatRange`, Android's line without the brackets.
  - `CInterestingEvents::Add` (602590, PedIntelligence.cpp, #2387): the `vPos` reference goes, and
    `DotProduct(pEntity->GetPosition(), m_ViewVec) + fPlaneDist` matches. That argument order is libGTASA's line 5730
    (solo54's reading). PC's code adds the negated plane distance (`fchs`, `fadd`) where mobile's subtracts, so the
    negation stays: it's PC's form, not a workaround. solo54 measured this form at 23 bytes before the GetPosition switch.
- Still off (unchanged unless noted), so the tags stay:
  - #1766: Process_Editor (the bracket-free `XValues * 0.02617994f / 19.0f`, Android's, doesn't fold: the constant
    is 0.02617994 and not the folded one), Process_DW_PlaneCam2, ApplySpringCollisionAlt, the four World.cpp DiCo
    pairs, FindSplinePathPositionFloat, DrawSubtitles, DrawHelpText, GetClockTime, ProcessBoatControl,
    AddSingleWheelParticles, both DoBulletImpact sites, GeneratePedCreationCoors, LivesInThisNonOverlapSector (six
    functions off, as it's inlined).
  - #2504: ApplySpringCollision with Android's product. #2503: the Radar texCoord `/=` (DrawRadarSection off).
  - #2518: StartShake_Train, KillPedWithCar, PushPeds without their unused local.
  - #2387: ComputeClearTarget, FxEmitterBP_c::Render (both forms), DrawContollerScreenExtraText.
  - #1153, #2116 (Physical.cpp's ApplyCollision pair), #2151 (both PedGeometryAnalyser sites), #454 (both
    PedGeometryAnalyser sites; Ropes.cpp's is in CRope::Update's draft, so try-func can't judge it), #2437, #2514
    (Ped.cpp's fOldZ), #1164, #2011, #2505 (Weapon.cpp), #1162, #1691 (both), #2371 (the three fAngle splits: five
    Planes.cpp functions off), #2345, #2443 (Bike.cpp and Collision.cpp), #2344, #2264, #2515 (TaskBasic.cpp's
    m_endTime), #628, #2331, #2397 (TaskAttack.cpp's fFrontAngle), #1855, #2103 (Process_DW_HeliChaseCam's lerp).

**Learned**
- The GetPosition switch changes code that reads GetPosition() inside a DotProduct's arguments, as in
  CInterestingEvents::Add, and not only code that subtracts positions. A tag on a GetPosition() local is worth trying
  again after a header change like that.

**Left**
- Not tried: the sites in held chunks (carctrl.cpp #27, Heli.cpp #277, WaterLevel.cpp #287, the audio units, the
  script handlers, Automobile.cpp, Camera.cpp's large functions), the pads (train.cpp), headers (TimeCycle.h,
  AnimBlendClumpData.h), replay.cpp's packets with no class (#1062), and the RenderWare sites (VC6, which today's game
  header changes don't reach).
