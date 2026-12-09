# 2026-11-14: the original's DWARF declarations in PedGroup.cpp's headers (solo80)

From main at 1eec24cff, for #1602 (PedGroup.cpp's pad for `CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTasks`,
5f8180, which needs `??0CTaskComplexSequence@@QAE@XZ` at 7 mod 64), following solo78's measurement (#2497).

**Done:** added what Android's DWARF (libGTASA.so, through `build/dwarf-headers` of `../gtasa-android`) declares and
ours lacked, header by header, skipping what looks mobile-only (save/serialise, `CountTasks`/`CountEvents`, aim
magnetising, the 4-argument `AddDecisionMaker`/`LoadDecisionMaker`). After each, `il-dump.py` gave the constructor's
number (pad of 27 in place) and a full build said what flipped:

| header | added | ctor number | flips besides PedGroup |
|---|---|---|---|
| (main) | | 34247, 7 | |
| PedIntelligence.h | `CDecision`, `CDecisionSimple`, `CDecisionMaker`, `CDecisionMakerTypes`, `CDecisionMakerTypesFileLoader`, `CVehicleThreats` (moved out of 14 files' local copies), and the scanners' and `CPedIntelligence`'s missing members | 34662, 38 | Camera.cpp's ArrestCamOne, HeliChaseCam, CamManCam (#2103's pad) |
| pathfind.h | `CNodeAddress`, `CLinkAddress`, `CCarPathLink`, `CPathNode`, `CPathFind` members | 34719, 31 | the same, and Stats (#1259) |
| Physical.h (alone) | the float overloads, `GetSpeed(x, y, z)`, the getters | 34758, 6 | shopping's `LoadStats` and ControllerConfig's `GetControllerSettingTextKeyBoard`: no pads, so it was backed out |
| Ped.h | 14 methods, 2 statics | 34746, 58 | CamManCam |
| Quaternion.h | constructors, `Set`/`Get` of RwV3d, `Add`, `Subtract`, `*=`, `/=` (and `<rtquat.h>`) | 34770, 18 | ControllerConfig, Init_overlay's `LoadHandlingData` (no pads), #1157, HeliChaseCam |
| Physical.h again, with Quaternion.h | | 34809, 57 | CamManCam only |
| Vehicle.h | `ClutchDisengaged`, `GetVehicleUpgradeArray`, the dirt getters | 34818, 2 | none |
| AnimBlendAssociation.h | its 14 declarations | 34837, 21 | ControllerConfig and `LoadHandlingData` (no pads): backed out, and again on top of the rest |
| PedGroup.h | `operator=`, the allocators' destructors, the static classes' constructors, two getters, `_pad2d1` dropped | 34847, 31 | none |
| PedAttractor.h | `CPedTaskPair` moved there, PedGroup.h includes it (with `<vector>`, Pools.h) | 42593, 33 | none |

The final tree differs from the original in 5f8180 only (9 bytes, `mov edi, [esp+10h]` and `mov ebx, [esp+254h]`
swapped at 5f8466). With no pad the constructor would be at 6 mod 64, one short, so the pad stays (re-tuned to 1, it
matches, and `try-func.py --all` and the non-matching link pass), and #1602 stays open.

**Learned:** `GetControllerSettingTextKeyBoard` (52fe10) and `LoadHandlingData` (5bd830) are count-fragile with no pad:
each moved with the headers' counts here, so a header change ahead of them needs a full build. Radar.h's gaps are the
draw functions' mobile parameters (widget alpha, circle size), so nothing there was added; its three other names
(`SetRadarMarkerState`, `TransformScreenSpaceToRadarPoint`, `GetBlipDifferenceToPlayer`) have no PC evidence yet.

**Next:** Camera.h (solo79's), AnimBlendAssociation.h (waits for a count where ControllerConfig and LoadHandlingData
keep matching), Matrix.h, Rect.h, World.h, ModelInfo.h, VisibilityPlugins.h and the smaller gaps in solo78's list.
