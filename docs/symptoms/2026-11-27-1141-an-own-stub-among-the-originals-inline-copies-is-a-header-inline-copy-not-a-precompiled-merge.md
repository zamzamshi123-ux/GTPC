# An own stub among the original's inline copies is a header inline's copy, not a precompiled merge

Family: tools

**Symptom:** a copy census of LINK 7.0's layout finds a unit whose header-inline copies are in the original's order
among themselves, but one or two of the unit's own functions sit in the middle of that run in the original. Ours come
after the whole run, and every copy after the stub's place is off by its size. cpo's census (#3750 7216644711) counts
310 copies that only follow own functions this way. It read the biggest case, PedIntelligence.obj with 102 copies, as a
precompiled header merging its inlines at another offset. In 209 of the 310 the own function is a 16-byte stub with
no caller that our sources write as a free function in the `.cpp`:

| unit | stub | between the original's copies of |
|-|-|-|
| PedIntelligence (102) | 5feba0 `PedIntelligenceReturnFalse` (`xor al, al; ret 4`) | `CSexyPedScanner::GetTimer` and `CNearbyFireScanner()`, both PedIntelligence.h |
| | 5fec80 `nullsub_402` (`ret`) | `~CDecisionSimple` and `CDecisionMakerTypes::GetEventIndex`, both PedIntelligence.h |
| streaming (38) | 406cd0 `nullsub_212` | `_sqrtf` and `CMaths::Floor` |
| | 407140 `EmptyStreamingFunction1` | `CStreaming::RequestAnimations` and `CTheZones::GetLevelPlayerIsIn` |
| | 407340, 407350 `EmptyStreamingFunction2`, `3` | `CTimeInfo::GetTimeOff` and `CRenderer::IsLoadingPriority` |
| script (38) | 4633d0 `ScriptReturnZero` | `CTimer::GetTimeElapsedInMillisecondsNonClipped` and `CEntity::GetIsStatic` |
| | 4634f0 `nullsub_236` | `CDecisionMaker::SetDefault` and `CPedIntelligence::FindTaskPrimaryByType` |
| | 463530 `nullsub_237`, 4650e0 `nullsub_238` | `CStreaming::EnableStreaming` and `CTaskSimpleNone()`; `CDecisionMaker()` and `CDecisionMakerTypes()` |
| Main (16) | 53d480 `EmptyMainFunction1` | the head of the run, ahead of `CCamera::UpdateViewMatrix` |
| Frontend (8) | 572d90, 572e90 `EmptyFrontendFunction1`, `2` | `CText::GetLoadedCDErrorText` and `CMousePointerStateHelper`; `CPad::GetRightMouseButtonJustDown` and `CRenderer::SetLodDistanceScale` |
| tag, phones, TimeCycle, StencilShadows (7) | `EmptyTagFunction`, `nullsub_234`, `ReturnFloat`, `nullsub_449` | `CAtomicModelInfo`'s head; Pad.h and AnimBlendAssociation.h; `CTimeCycleBox()` and Clock.h |

**Try:** read such a stub as a header inline's copy at its header's place, and look for the inline among what the
header declares there (as [11-13-0426](2026-11-13-0426-an-unnamed-stub-next-to-a-files-copies-androids-neighbouring-declaration-or-first-function.md) did for TaskPolice's GetCriminal), not for a precompiled-header order.
- **A precompiled merge can't put it there.** A precompiled inline's copy merges in where the unit's own IL passes its
  `.pch` offset ([11-25-1428](2026-11-25-1428-a-precompiled-inline-holds-its-caller-when-its-offset-in-the-creators-il-is-past-the-callers-offset-in-the-units.md)).
  Two stubs defined next to each other differ by a few dozen bytes of IL. The original has 19 copies between
  EmptyStreamingFunction1 and 2 (our streaming.cpp:141 and :145) and 13 between ScriptReturnZero and nullsub_236
  (script.cpp:182 and :187). In PedIntelligence both neighbours of each stub are PedIntelligence.h's own copies.
- **cl 13 emits a copy of every inline the unit's compiled code refers to**, inlined or not, in the header's order, ahead
  of the unit's functions. In a scratch unit, `struct V { bool IsThreat(int) const { return false; } void Clear() {} };`
  gives copies of both, between the header's neighbouring copies, when one function inlines `v.IsThreat(i)` in a loop
  and another has only `if (0) v.Clear();`. A reference from an inline body that nothing compiles emits nothing.
- **PedIntelligence's first stub, tried** (pchc, on 631c4d8fc, scratch only): Android's PedIntelligence.h:306 declares
  `bool CVehicleThreats::IsThreat(const CVehicle &) const;` with no body, between CSexyPedScanner and CNearbyFireScanner,
  as ours does (:255). `xor al, al; ret 4` is that member returning false. With the body `{ return false; }` and a
  call in ScanForVehicleThreatEvents (a loop on the DWARF's `i`), its copy comes out exactly between
  `CSexyPedScanner::GetTimer` (5feb90) and `CNearbyFireScanner()` (5febb0). The call is invented, and nullsub_402 has no
  candidate that clear, so the copies after 5fec80 would still be 16 bytes off. It wasn't kept.
- The other 101 of the 310 follow functions with code (AEUserRadioTrackManager's InitializeUtrax 23, AESoundManager's
  `CAESound(CAESound &)` 16, TaskFlee 9, TaskPolice 7, TexturePool 6, Entity 6, AnimBlendNode 5): holds and vtable
  groups, not stubs.

Kit (backed up to ~/.cache/gtasa-maintainer/pchc/): `kit/stubs.py` lists the stubs among copies with their bytes and
neighbours' headers, `kit/unitorder.py` compiles a unit and prints its `.text` order against the original's (`ALIAS=` for
a renamed copy), `kit/trial_pi.py` is the IsThreat trial, `e2/` the scratch unit.
