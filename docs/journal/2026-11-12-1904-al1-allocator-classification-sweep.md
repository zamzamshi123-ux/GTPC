# 2026-11-12: al1, the close register drafts classified with the allocator log

Task: for every close draft (under about 40 bytes off) that differs only in registers, run the allocator log (#2036, #2047)
and classify it: (a) the priority order is wrong and the source has a natural way to change it; (b) the numbers are fixed by
the optimiser; (c) it isn't allocation. Then work the (a)s.

**Done**
- `try-func.py SOURCE ADDR --symbol S --flags /DNONMATCHING` over all 336 `nonmatching` rows. 74 were the original's size
  and under 40 bytes off. Each of those went through `--diff`, and every differing line was sorted by a script into register
  only, stack offset only, relocation only, or other. 30 had register-only lines. 4 of the 30 were skipped:
  `CCam::Process_AttachedCam` (512b10) is Camera.cpp, a claimed area, and 51a740, 51cc30 and 535fa0 are in
  config/rewritten.csv. 3 more have over 200 other lines (46d050, 472310, 4e2ee0), so they're not register drafts at all.
  The rest were read by hand, and the allocator log was run where variables really change registers.
- Comments now carry the log's numbers on 8099f0 and 61dd00, and the cause on 4e50e0 and 5dd100.

| Address | Function | Class | Why |
|---|---|---|---|
| 45de40 | `CReplay::IsThisVehicleUsedInRecording` | b | explained (na9): pPacket 100 against the buffer 86 and Offset 72; the original needs it below 72 |
| 4cae40, 4cae60, 4cae80 | `_rwD3D9RasterRender`, `...Fast`, `...Scaled` | c | the argument registers follow the static callee 4cad90's convention, a draft (zsrv's tiny6) |
| 4e50e0 | `CAEPedSpeechAudioEntity::RequestPedConversation` | c | pPed1 ebx, pPed2 edi on both sides; the two `GetAllocatedVoice` calls run in the other order |
| 4e7630 | `CAEPoliceScannerAudioEntity::Service` | c | block layout: branch targets and the jump table's place differ |
| 501650 | `CAEVehicleAudioEntity::ProcessPlayerJet` | c | scheduling: an `and` and an x87 store interleaved the other way |
| 588050 | `CRadar::DrawBlips` | c | scheduling and stack slots, with registers following |
| 5dd100 | `copyAtomicGeometry` | c | the loop's induction pointer is the other triangle array (the walked one is C2's tv271, esi on both sides) |
| 5e65a0 | `CPed::PreRenderAfterTest` | c | scheduling of stores round two pushes |
| 6098f0 | `CPlayerPed::ProcessAnimGroups` | c | base/index order in a `lea` |
| 61dd00 | `CTaskSimpleFightingControl::MakeAbortable` | b | pEvent 51, pPed 12, iPriority -3, this -5; the original needs this above pPed. this is live through every event test unreferenced, and Android's text gives the same numbers |
| 66ebe0 | `CTaskComplexFollowNodeRoute::CalcGoToTaskType` | c | base/index order in one `lea` |
| 6dbce0 | `CVehicle::ProcessBoatControl` | c | x87 operand order and scheduling |
| 6dd6f0 | `CVehicle::DoSunGlare` | c | scheduling of stack stores |
| 6feda0 | `CCustomRoadsignMgr::CreateRoadsignAtomicA` | c | x87 stack operands (zsrv's x87a) |
| 7486a0 | `InitApplication` | c | its argument register follows WinMain's draft (zsrv's tiny5) |
| 749f70 | `RpClumpClone` | c | two loads scheduled the other way round |
| 75eed0 | `_rpD3D9GetVertexShader` | b | low 74 (esi) and index 72 (edi) against desc at -44, which the original keeps in esi; desc is live through the whole search unreferenced. Its comment lists the forms tried |
| 7ee740, 7f12f0, 7f2160 | `CameraBuildPerspClipPlanes`, `MatrixMultiply`, `MatrixInvertGeneric` | c | x87 operand order |
| 7f7730 | `_rwD3D9CameraClear` | c | base/index order (na15) |
| 7fb480 | `_rwD3D9Im2DRenderOpen` | c | block layout: the last test branches back to the shared return in the original; the ecx/edx swap comes with it |
| 801e90 | `RwFreeListForAllUsed` | c | the sum's association (its comment) |
| 809780 | `FrameSyncHierarchyRecurseNoLTM` | b | explained (il3) |
| 8099f0 | `HeapFreeBlocksNewEntry` | b | freeBlocks 65 (order 13) against heap 61 (order 10); heap needs 4 more. Eleven spellings of the tests and returns leave the numbers or make other code |
| 80b5d0 | `assignindex` | c | base/index order in two `lea`s |
| 816a80 | `_rpMatFXD3D9VertexShaderAtomicDualRender` | unresolved | eax/ecx/edx picks for short temporaries, where ties go to eax and the original has ecx; not reduced to a range |
| 81ea70 | `_rwD3D9DecompressDXT3` | b | explained (na15): r at -24 against the counter's 280 |

So (a) 0, (b) 6, (c) 23, unresolved 1 (30 classified, 4 skipped).

**Learned**
- Most close "register" drafts aren't allocation at all. Before the log, check on both sides which register holds each
  variable at a store. If the variables keep their registers, the swap is call order, an induction variable or the
  layout (docs/symptoms/2026-11-12-1904).
- Where the log does apply here, the range that loses is live through a long run of blocks it doesn't use: `this` in
  61dd00, desc in 75eed0, r in 81ea70. A natural form would have to change the code inside those blocks, so (b).
- The frame-only drafts (42f5a0 1 byte, 4a1940, 4c9680, 5ea220, 5f5a30) are stack-slot order, not the allocator. They
  aren't in the table.

**Decided**
- Nothing to work in step 2: no draft came out (a). Nothing was bent to suit the allocator, so there's no FAKEMATCH.

**Next**
- 816a80 needs its scratch temporaries matched to the log's `tv` ids before it can be classified.
- 61dd00: no form tried takes `this` above 12, as it would need `this` referred to in the event-type blocks.
