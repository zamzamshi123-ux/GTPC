# 2026-11-14: solo8, twelve copies from header accessors (pads flip)

**Done:** 12 still-asm copies match, each coming from an Android inline that our headers lacked or left without a body:
- `CCamera` (Camera.h): `GetInverseMatrix`, `GetMirrorInverseMatrix` and `Get{Left,Right,Bottom,Top}FrustumNormal` (420be0-420c30,
  carctrl.cpp's run, which `IsSphereVisible` now reads through), and `GetFrustumWorldNormals(_Mirror)` and
  `GetFrustumPlaneOffsets(_Mirror)` (532860-532890, Entity.cpp's run, through `GetIsBoundingBoxOnScreen`)
  ([symptom](../symptoms/2026-11-14-0143-androids-body-less-accessors-are-pcs-inlines.md)).
- `CMatrix::Scale(float, float, float)` (5a2e60, ProcObjects.cpp's run): `Scale(float)`'s loop, one factor per column,
  as dc4 (2026-11-12-0850) found and backed out then because Process_DW_CamManCam had no pad.
- `CVehicle::SetCarDoorLocks` (438400, cheat.cpp's run): Android's inline. The vehicle cheat calls it as Android does.
  script3.cpp still stores the member, and is zyqvolt's to change.
- `config/functions.csv`: the units of these rows and of #2358's (5b5360, 5b32e0) and #2360's (420d90) are corrected.

**Pads:** a full build differs from the original only in four padded functions: `CCam::ProcessArrestCamOne` (518500,
#2205's ArrestPads, 9 bytes), `CCam::Process_DW_HeliChaseCam` (51a740, #2103's CameraPads, 4 bytes), Stats.cpp's
#1259 pad (55a780, 3 bytes) and PedGroup.cpp's #1602 pad (5f8180, 9 bytes). Process_DW_CamManCam and #1157's
function don't flip with all four changes in. Left for the maintainer to retune. The copies were accepted against a
matching build made before the header changes.

**Next:** Camera.cpp's own run (509860-509a20, filed under Pad.cpp) and its other copies stay with Camera.cpp's owner.
