# cl 13 gives the same bytes for a `for` or a `while` loop head and for swapped independent inline setters, but not two stores to one object or swapped `&&` operands

Family: order

**Symptom:** libGTASA's inlined-call lines put a loop's first-element getter on a declaration line
(`GetHeadPtr()`, `GetSize()`), and its step after the body's calls, where ours has a `for` head. Or two inline setters
come in the other order from ours, and it isn't clear whether moving them risks PC's bytes.

**Try:** move them; cl 13 gives the same bytes for these (icl2, #3852, each with a whole-file try-func):

- `for (p = list.GetHeadPtr(); p; p = p->GetNextPtr()) body` and `CPtrNode *p = list.GetHeadPtr(); while (p) { body; p
  = p->GetNextPtr(); }`: CQuadTreeNode::GetAll, GetAllMatching(CRect), ForAllMatching(CRect) and both DeleteItems
  (QuadTree.cpp:67-69 and on), CCarCtrl::SlowCarDownForObjectsSectorList/SlowCarDownForCarsSectorList and
  CPlayerInfo::FindClosestCarSectorList, as the CVector2D overloads already were
  ([11-14-0240](2026-11-14-0240-a-loops-header-rows-tell-a-for-from-a-while.md)).
- `for (i = pool.GetSize(); i--;)` and `int32 i = pool.GetSize(); while (i--)`: CCarCtrl::RemoveDistantCars and
  CCarAI::UpdateCarAI, GetSize's call line being `i`'s declaration line. The rows fit both keywords here, as in
  [11-20-0711](2026-11-20-0711-r15c-gives-a-for-init-declaration-its-own-lexical-block-so-a-function-level-loop-variable-was-declared-before-the-loop.md);
  icl2 chose `while` as elsewhere.
- Independent inline setters in either order: SetIsStuck/SetIsInSafePosition (CPhysical::ProcessShift,
  CBike::ProcessControlCollisionCheck), SetGasPedal/SetBrakePedal/SetIsHandbrakeOn (CBike::ProcessAI),
  SetBlendAmount/SetBlendDelta/SetFlag (CTaskSimpleBeHitWhileMoving::StartAnim), SetAnimBlock/SetRunCompressed/
  SetNumSequences (CAnimManager::LoadAnimFile, AnimManager.cpp:624-626), and CEntity::GetBoundRect's `CRect rect;` ahead
  of GetBoundingBox. Each now has libGTASA's order.

Two cases change PC's bytes, and they keep PC's order with an RV note: two stores to the same object
(CTaskSimpleFacial::ProcessPed's SetFlag then SetBlendDelta on one association, 338/339, where cl keeps the stores in
source order and PC stores the delta first; TaskSecondary.cpp:146) and swapped `&&` operands (CGameLogic::Update's row
309:35 puts `OldTimeSinceEvent <= 3000` first, and PC tests TimeSinceEvent first; gamelogic.cpp:219).
