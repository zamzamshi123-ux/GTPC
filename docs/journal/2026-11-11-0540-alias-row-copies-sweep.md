# 2026-11-11: inline copies found by sweeping alias rows

**Done:** a sweep of every alias row whose label is the entry of a function still in asm (150 rows in Game files,
skipping claimed units), compiling the row's file and comparing, found 17 copies the files already emit:

- matching: CTaskSimpleWaitUntilLeaderAreaCodesMatch's ??_G and destructor (5f6880, 5f67e0, PedGroup.cpp),
  CMaths::Abs (406d10, carctrl.cpp), CPool<CEntryInfoNode>::New (536d10, EntryInfoList.cpp),
  CEntitySeekPosCalculator::ComputeEntitySeekPos (46a5f0) and CGlass::IsObjectGlass (46a760, script10.cpp),
  CEntity::IsInCurrentArea (407000, Renderer.cpp), CMaths::Sin and Cos (41bce0, 41bcf0) and
  cHandlingDataMgr::IsFrontWheelDrive (6a0480, Automobile.cpp), CGeneral::GetRandomNumberInRange(float, float)
  (41bd90) and CMaths::Min (404330, Physical.cpp), IsMIMagnet (59f050, Object.cpp);
- dual (SecuROM-moved): CPool<ColDef>::New (411030, ColStore.cpp), CTxdStore::GetTxd (408340, streaming.cpp),
  CAnimNameDescriptor's constructor (46a340, script10.cpp), CPool<CObject>::GetIndex (465070, script3.cpp).

IsInCurrentArea and IsMIMagnet needed `? true : false` in their headers (a symptom file has it); the build still
matched after both.

**Left:** CPedModelInfo's constructor and destructor and the two CStore destructors (4c57a0, 4c62f0, 4c6370, 4c6390)
compare clean from ModelInfo.cpp, but PedModelInfo.cpp's chunk (#94) is held. CPathNode::GetCoors (667310, TaskGoTo.cpp)
is 6 bytes off, a `fild` scheduled after the copy where the original has it before, with four shapes tried. The copies
of CVector's constructor (404350) and TreatAsPlayerForCollisions (541f70) are known cases (#1599). The other rows were
functions the file doesn't emit, CRT names and libjpeg.
