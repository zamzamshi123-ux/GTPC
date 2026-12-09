# 2026-11-12: asm-stub identification, Entity.cpp to DummyPed.cpp list (asm1)

**Done:** went through the 111 still-asm functions of nearmiss/asmleft1.txt (almost all 16-byte unreferenced copies),
placing each by its run's emitter, the members it touches and Android's headers. 18 now match:

- EventHandler.cpp: CPedIntelligence::GetTempTaskEventResponse (4b85d0) and GetTaskSecondarySay (4b8600), which HandleEvents
  and the building-collision response use as Android does; CAnimBlendStaticAssociation::IsFlagSet (4b84e0), whose body
  takes `? true : false` (test/setne).
- Events.cpp: CTaskSimpleFight::GetNoHitFallFlagSet (4abdf0), called by the ComputeDamageAnim draft; the move test is
  `<= MATTACK_3` (cmp 2/jg).
- Main.cpp: the empty PrintMetrics (53d830, between DoFade and DoRWStuffEndOfFrame as in Android's file) and
  CCamera::UpdateViewMatrix (53d490).
- SurfaceTable.cpp: SurfaceInfos_c's empty constructor and destructor (55d0c0, 55d0d0; main's #2072 added the definitions
  for the initialisers at the same time, without the two slots).
- Frontend_PC.cpp: CPad::DPadLeftDown/DPadRightDown (57c380, 57c390), bodies `? true : false`.
- Frontend.cpp: CMousePointerStateHelper::SetUpAndDownInverted (572da0); Pad.cpp: its GetLeftAndRightInverted and
  GetUpAndDownInverted (53ed40, 53ed50), used by UpdateMouse.
- streaming.cpp: CCamera::GetMatrix (406dc0), read in DeleteRwObjectsBehindCamera.
- AtomicModelInfo.cpp: CBaseModelInfo::IsVisibleFromDistance (4c4310), in GetAtomicFromDistance as Android has it.

**Learned:** new inlines in shared headers flip 518500/55a780/5f8180; declaring in the header and defining `inline` in the
emitting .cpp kept them (symptom 2026-11-12-2152). PedGroup's pad went from 50 to 45.

**Left, with what's known:**
- 572eb0 is `return ms_Slots[i]` by value, Android's CGenericGameStorage::GetSlot; but PC's GetSlot returns a reference
  and is accepted at 619020 (PCSave.cpp's `lea` copy), so one of the two names is wrong.
- 4abcd0 (`[ecx+1Ch]`) sits where CEventDamage::GetWeaponUsed belongs in Events.cpp's run, but the name is accepted at
  685720 (TaskPlayer.cpp) (#1964).
- 4082f0 and 424200 are CModelInfo::GetColModel(int) and GetBoundingBox(int) (same bytes), streaming.cpp's and
  carctrl.cpp's copies, in an order nothing settles.
- 54e8c0 (`[ecx+50h]`) is CMatrixLink::GetNext or CMatrixLinkList::GetFirstInList1, 54e8d0 (`lea [ecx+54h]`) a
  CMatrixLinkList accessor for &m_lastLink1: no Placeable.cpp function decides which.
- 447010 is `&CVehicle::m_upgrades` (garages.cpp), 5a4120 `ms_streamingBufferSize << 12` (ClothesBuilder.cpp, not Android's
  GetStreamingBufferSize), 5b2ab0 CColAccelItem's compiler-generated constructor (no user in PC's ColAccel.cpp), 59f040
  `&CWorld::ms_listObjectsWithControlCode`: no Android name or user.
- 59f020 SetTypeObject: the Object.cpp-inline form works but its Entity.h declaration needs one symbol fewer ahead of
  518500 and 55a780.
- 4a1340/4a1360 (SinTabel/CosTabel) and 4a1390/4a13a0 (const CMatrix::GetTranslate, CCamera::GetOldMatrix, used by
  fxEmitter's trails): blocked by RotateVecAboutVec (dc4, #77).
- Camera.cpp's, carctrl.cpp's, Collision.cpp's, replay.cpp's, Game.cpp's and Renderer.cpp's runs were skipped (open PRs).
