# Untried copies, round 5 b (folders from M on)

**Done:** the alignment sweep of #1939 over units under src/Game folders from "M" on, then the same comparison without the
window and over the `--nonmatching` objects. 58 copies matching: 34 the strict alignment named, 15 more already emitted
out of the original's order (symptom 0750, `RasterCreatePostEffects`'s own copy among them), 1 from a source change
(PostEffects.cpp calls Android's `CSpecialFX::TriggerCameraFlash`) and 8 that only a draft emitted, brought out by
taking four drafts out of `#ifdef NONMATCHING` (streaming's ConvertBufferToObject, clouds' RenderBottomFromHeight,
TaskAttack's FightStrike, TaskCarUtils' CTaskUtilityLineUpPedWithCar::ProcessPed with its includes): they stay drafts.

**Learned:** the windowed alignment misses real functions defined far from their copy's slot and copies emitted in another
order; a whole-object byte comparison plus a first-definer check finds them. Adding `CTaskComplexKillCriminal::GetCriminal`
(Android's) to TaskPolice.h flips `CCam::Process_DW_CamManCam` (51b120) through Camera.cpp's includes, so `68b5a0` stays.
PedFight's KillPedWithCar draft can't be compiled in the matching build without un-gating AnimManager.h's draft-only
animation IDs and PedIntelligence.h's `friend class CPed`, so `5f0020`/`5f0030` stay.

**Next:** `6c8df0` (`CMatrix::GetRwMatrix`, only Planes' PreRender draft emits it, but Bmx.cpp's matching object also defines
it); `4073a0`/`610d30` (`CVehicleModelInfo::GetFlag`-style bit tests: the original's copy uses `test`/`setne` where
Android's body gives `neg`/`sbb`, a header change touching many inlined callers); TaskPolice's `68b5f0`/`68b600` (a
negated `m_bQuitAfterOpeningDoor` read, no Android body has it); `677ef0`, `677f20` (`ClearPedStuckInAir`, which needs a
CPedIntelligence inline member and so moves 4c2610).
