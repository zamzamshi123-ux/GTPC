# A workaround that waited on a header or another function can go once that lands

Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-15.

Family: tools

**Symptom:** a FAKEMATCH tag, or its issue, says the natural form needs something that wasn't there at the time: a
header inline in Android's form (`CGeneral::GetRandomNumberInRange(int32, int32)` used to subtract), a member a header
couldn't take yet (`CVector::Set`), or another function's draft compiled ahead of it.

**Try:** check whether it has landed since, and try Android's text again. On 2026-11-11 three had: the clouds' position
shifts in `CClouds::VolumetricClouds_Create` (715f40, #1169) and `CPedGroupPlacer::ComputeRandomisedGangSize` (#849)
match calling `CGeneral::GetRandomNumberInRange`, Heli.cpp's `SetVector` is `CVector::Set` (6c4560, 6c45b0, #791),
and `CPlane::DoPlaneGenerationAndRemoval` (#1668) only needed `FindPlaneCreationCoors`, which matches now. Search the
open cleanup issues for "once", "when ... is matched" and header names, and the tags for "yet".

**Another (2026-11-12, fm12):** `CCarCtrl::SteerAICarWithPhysicsFollowPreRecordedPath` (432dd0, #1084) kept the
recording's speed in two locals, y declared first, so that the y speed loaded first. Since #1681 put record.h's
`GetSpeedX/Y/Z` quotients in parentheses, Android's one expression,
`CMaths::Sqrt(pVehState->GetSpeedX() * pVehState->GetSpeedX() + pVehState->GetSpeedY() * pVehState->GetSpeedY())`,
loads y first by itself and matches. The other carctrl.cpp locals-count tags (#1328's 422620 and 42f3c0, #1696's
42aeb0) didn't move with the pathfind.h getters' parentheses.

**Two more with no named cause (2026-11-12, fm13):** some tags' natural forms just compare clean on a later main, the
workaround's register or operand-order tie having moved with header changes since. `CPacketVehicleUpdate::Extract`
(45ba90) and `CReplay::ProcessPedUpdate` (45ca70) match copying `pVehicle->GetMatrix()` / `pPed->GetMatrix()` without
#1066's `(const CVehicle *)` cast, and `CVehicle::PossiblyDropFreeFallBombForPlayer` (6e07e0) matches Android's text
outright (#1161's matrix reference, x-offset local and per-component sums gone). Retrying each tag's Android form on
current main, before any new lever, is cheap: of about twenty such retries that day these three functions were the only ones to come right.
