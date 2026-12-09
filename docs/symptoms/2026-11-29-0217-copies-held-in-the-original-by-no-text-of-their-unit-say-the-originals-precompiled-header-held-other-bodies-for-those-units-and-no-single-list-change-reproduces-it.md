# Copies held in the original by no text of their unit say the original's precompiled header held other bodies for those units, and no single list change reproduces it

Family: calls

**Symptom:** the original holds a copy, or writes one mid-run, where nothing in the unit's own text can make cl 13 do it,
and libGTASA's definition order, which puts the rest of the object in place, leaves exactly that copy out. Each case
names a header that would have to be precompiled (or not) in the original, against what our precompiled.h does for that
unit.

**Try:** list them as evidence for the `.pch`'s content, and measure the change as a whole build before acting on it.
The evidence (zsrv's anc and pcb, #3750 [7247300784](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7247300784)
and [7247327038](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7247327038); the maintainer's cpo5):

| unit | what the original does | what it needs |
|-|-|-|
| handy (NO_PCH_UNITS, tools/build.py:217) | GETANIMHIERARCHYFROMATOMIC's copy (734a10) right ahead of GetSkinHierarchy (734a20, src/Game/RwStuff/handy.cpp:171). Ours writes it first: handy.h's bodies are the unit's first IL. The call form isn't backed (libGTASA's GetSkinHierarchy, its handy.cpp:433, has no inlined record) and doesn't move the copy | handy.h precompiled |
| 2dEffect | libGTASA's DIE order puts the whole object in place but RpGeometry2dEffectDestructor (src/Game/Renderer/2dEffect.cpp:588) and PluginAttach (:599): own 0 → 2. The Destructor reaches only header inlines (2DEffect.h's Shutdown, DESTROYATOMIC) and CMemoryMgr::Free, so its wait is P | 2DEffect.h/handy.h precompiled |
| AEStaticChannel_PC | libGTASA's order with SynchPlayback (src/Game/Audio/AEStaticChannel_PC.cpp:210) and Service (:227) held: their keys are 9,085 and 9,723, CTimer::GetTimeInMilliseconds is at `.pch` 1,125 | Timer.h's bodies past ~9.1 KB of own IL |
| AnimBlendNode (NO_PCH) | InitSlerp (src/Game/Maths/Quaternion.h:121) waits in round 2; its references (DotProduct, CMaths::ACos/Sin) all come earlier | Maths.h's bodies after it: Maths.h precompiled, Quaternion.h own |
| cover | CPointList() (src/Game/Task/TaskAllocator/formation.h:48) waits on CVector() (`.pch` 13,310 against key 4,425) and on `??_H`, the CVector[24] vector constructor iterator, as its first user | CVector() ≤ ~0x1149 in the `.pch` and an earlier `??_H` user |
| IplStore, Physical, Collision, carctrl, script11 (EMPTY_PCH_UNITS) | the 10 `epch` rows: IplStore's CMaths::Min, CVector() and CVector2D(const CVector &) at 404330-404360, after the CRect run. Under the empty `.pch` Maths.h and Vector.h are parsed ahead of Rect.h whatever the include order | the maths headers precompiled, but not what follows |

cpo5 has the `epch` rows
([its journal](../journal/2026-11-29-0045-cpo5-census-after-the-second-pch-three-work-packages-and-the-securom-pass-refusals-knock-on-bytes.md),
"What nothing explains yet"). pcb's side lead, CompressQuaternion and DecompressQuaternion in CompressedFloat.h
(libGTASA's CompressedFloat.h:104, :112), landed as wp6's #4352 (src/Game/Collision/CompressedFloat.h:80-90): copies -2.

**Measured as list changes, they don't hold up.** The maintainer's wp6 tried each as a precompiled.h change
([its journal](../journal/2026-11-29-0140-wp6-the-quaternion-pair-in-compressedfloat-h-and-the-precompiled-headers-levers-measured-for-a-ruling.md))
and zsrv's pchz ran them as whole builds with `.bss` (#3751
[7249101494](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7249101494); `fm/pchz/`, a control
that reproduces main exactly):

| change | copies | own | image | other |
|-|-|-|-|-|
| main 976d19b1c (pchz's control) | 230 | 9 | 88,842 | build `matches` |
| handy.h and 2DEffect.h at the end (pchz) | 239 | 17 | 100,943 | build doesn't match: 5 functions' bytes (Camera ×2, Stats, PedGroup, AEPoliceScanner) |
| handy.h at any of 10 places (wp6, per unit) | 232-236 | 9-29 | | PedGroup 5f8180 and RenderStencilShadowVolumes broken at every place; 2dEffect's run and ModelInfo's DESTROYATOMIC don't move |
| Timer.h after AnimManager.h (pchz) | 221 | 40 | 200,438 | `.bss` differs in 6 objects |
| Timer.h later, 4 places (wp6, per unit) | 221-223 | 37-47 | | TaskCar, TaskFlee, TaskGoTo and messages hold 5-8 each |
| a third, maths-only header (Maths.h, Vector.h, Vector2D.h, matrix.h) for IplStore, Collision and AnimBlendNode only, with #4352 (wp6) | 224 | 9 | 88,191 | same `.bss`; IplStore's three come in, its GetPosition goes out; every other unit loses with every text |

handy.h, 2DEffect.h and Timer.h later are **no**. Only the third header helps, for three units, and it's a build
mechanism like #4346's, so it waits on the user's ruling (and on wp4's IplStore, Collision and carctrl lines). So
the evidence is per unit: whatever the original's `.pch` held for these units, it wasn't our list in another order.
