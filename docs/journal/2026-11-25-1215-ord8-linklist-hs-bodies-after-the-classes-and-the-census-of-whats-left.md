# 2026-11-25: #3750 (ord8) LinkList.h's bodies after the classes, and the census of what's left

**Asked:** after #4120, list every object still out of place and what each held function waits for, by cause; fix
the causes an allowed change can fix (definition order, include order, declaration order in a header where the
compiles confirm it, Android's order); write down what the rest would need.

**Baseline:** inl2's tree 080bffe28 (#4120 as merged), `matches`. `link7.py --compare`: 187 of 11735 functions out
of place in 82 objects. A scratch `sweep.py` over the game's cl 13 units: 175 (the other 12 are RenderWare's).

## Done

- **A fresh definition-order search:** `reorder.py --dry-run --rounds 2 --time 90` (Android's order among its
  candidates) over all 81 objects but Camera.cpp. No better order anywhere: #4120's header moves freed nothing more.
- **LinkList.h in libGTASA's layout.** libGTASA's DWARF defines CLink's Insert and Remove at LinkList.h:75/87 and
  CLinkList's Init, Shutdown, Clear, Insert, InsertSorted and Remove at 99-180, after both classes; ours had them in
  the classes, where Init, Insert and Remove waited to the end of each unit (symptom 2026-11-25-1200). Written after
  the classes with the same bodies: sweep 175 to 168, the same bytes. Then reorder.py: Collision.cpp 6 to 1 (three
  guards renamed, its line-of-sight statics now in config/data's address order), AnimManager.cpp 3 to 1;
  streaming.cpp 3 to 1 without a reorder.
- **The payment.** The change is in the precompiled header's closure, so it shifts every unit the same: +13 symbols
  (PedGroup.cpp's AllocateDefaultTasks 29198 to 29211, Camera.cpp's gHandShaker +13; 51a740 and 5f8180 broke). Paid
  with -13 in the same closure, all declarations Android and libGTASA declare but no file of theirs defines, with no
  config row and no copy in PC: LinkList.h's GetNumFree and GetNumUsed (-3 each: a class template's body-less member
  declaration costs 3), Vector.h's FromDivide (-3), Maths.h's NormalizeMultErr (-2), Timer.h's GetDebugTimer and
  Draw.h's GetLODDistance (-1 each). PedGroup's key is back at 29198 and Camera's gHandShaker at -2, inside its window.
  Each site has a comment. The others measured and not used: FromUnitCross (-3), DisableCutsceneShadows (-1).
- `link7.py --compare`: **178 of 11735 in 82 objects** (187), COMDATs from the wrong run 0 of 16173, `.bss` 240 of
  240. ord4's bsscmp: only Collision.cpp's `.bss` name order changes, and it's now config/data's address order.

## Census: the 178 by cause

| cause | functions | units | what it needs |
|-|-|-|-|
| a separate object in the original | 8 | Route.cpp 2 (Android's autopilot.cpp), ColStore.cpp 1 (ColTriangle.cpp), conversations.cpp 5 (curves.cpp) | new units for the maintainer (symptom 2026-11-24-2256). conversations.cpp in Android's order puts every CConversation* function in place (scratch compile), so with curves.cpp split out it's 0 |
| built under an empty precompiled header (pchm) | 40 | Matrix 12, AnimBlendAssociation 4, AnimBlendHierarchy 4, AnimBlendAssocGroup 3, AETwinLoopSoundManager 2, CarFXRenderer 2, CustomBuildingPipeline 2, PC_PlantsMgr_overlay 2, and 1 each in AnimBlendSequence, RpAnimBlendClump, AEWaterCannonAudioEntity, handy, Quaternion, VehicleAnimGroupData, font, credits, TxdLoad | the maintainer's build decision (#3750 comment 7148791932): 40 to 2 (Matrix.cpp's SetUnity and SetRotate(const CQuaternion &)) |
| Camera.cpp's count-fragile sides | 16 | Camera.cpp | ordc: the better orders cross 518500/51a740/51b850; three or more honest symbols ahead of 518500's keys |
| RenderWare's VC6 units | 12 | baimage.c 5, palquant.c 3, batextur.c 2, bageomet.c 2 | ordr: their better orders change code. In baimage.c `_rwImageOpen` and `RwImageDestroy` wait for callees defined later in ours and not in the original, so the original's text there differs |
| template bodies in the .cpp | 3 | TaskSeekEntity.cpp | libGTASA defines CTaskComplexSeekEntity's members in TaskSeekEntity.h (324-800); moving them is a header change with its own count cost, not measured |
| the rest, no allowed change found | 99 | 56 units, 1 to 6 each | 51 are held in the original and not in ours (the original's text held them: a callee below, or a waiting inline we don't have), 48 held in ours and not in the original. TaskAttack.cpp's 6, carctrl.cpp's 3 and pathfind.cpp's 3 are all held in the original. CPool's members (QuadTree's InitPool, CustomCarEnvMapPipeline and conversations' GetSlot wait for them) aren't freed by libGTASA's layout: written after the class as its DWARF has them (Pool.h:107-424) they cost +30 symbols and the sweep doesn't move, as they only call their own class's earlier members. Lead left: CVector::Magnitude's callers in place in the original (AECollisionAudioEntity, TaskPolice) |

## Gates

On d042e0c29 (#4120 and #4121) with this: `build.py` `matches`, original 23343eaae1b8ec10, patched equals
config/gta_sa_patched.sha256, `try-func.py --all` 0 failed, `--nonmatching --link-only` built, check-relocation 0
bytes with no pointer, `link7.py --nonmatching --check` 0, `gen-ide.py --check` 0, `check-build-tools.py` 0 problems.

## Learned

- A class template's in-class member calling another class template's member waits like ord6's later inline, and
  libGTASA's specification DIEs show which bodies were after the class. Read them by DIE offset: name tables mix up
  CLink::Insert and CLinkList::Insert (ordr had LinkList.h down as a name collision).
- A precompiled-header change shifts every unit by the same count, so a payment in the same closure that nets 0 keeps
  every count-fragile window without mapping them.

## Next

- What CPool's waiters wait for (not the layout: tested, +30 symbols, no change; scratch `poolout.py`).
- The maintainer's calls: the three file splits and the empty precompiled header units (48 functions together).
- Scratch: scratchpad/ord8/ (`census.py` waits per held function, `spec.py` DWARF definition lines by DIE offset,
  `dwflip.py`, `gates.sh`), backed up to ~/.cache/gtasa-maintainer/ord8/.
