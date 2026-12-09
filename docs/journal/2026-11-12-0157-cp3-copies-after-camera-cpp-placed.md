# cp3: inline copies, with Camera.cpp's place in `.text` worked out

## Done

26 still-asm copies match, each tied as cp2 did (2026-11-11-2121): the one still-asm slot with the name's bytes,
relocations masked, in the run of the first file in `.text` that emits it, with no reference of the name landing
elsewhere. cp2's sweep was re-run on main, with one change: Camera.cpp's out-of-line `CCamera::IsSphereVisible` (420c40)
no longer counts as where Camera.cpp's code starts, since it sits in carctrl.cpp's run
([symptom](../decompiling.md#the-build-the-tools-and-the-toolchain-tools)).

- carctrl.cpp's run (8): `4208a0` `CBoundingBox::GetBoundBoxMax`, `4209d0`/`4209f0` `CLinkAddress::operator==`/`!=`
  (one name each), `420ae0` `CGeneral::SetRandomSeed` (its `srand` call ties it among 168 names), `420af0`
  `CGeneral::GetRandomTrueFalse`, `420b00` `CTimer::GetTimeStepInSeconds` (tied by `ms_fTimeStep`), `420b10`
  `CSimpleTransform::SetTranslate`, `420e60` `CEventEditableResponse::SetResponseTaskType`. cp2 had 420b00 down as
  Camera.cpp's.
- Camera.cpp's run, 5096c0 to 509a20, right before `bIsLampPost` (8): `509720` `CDraw::GetFOV` and `509730`
  `GetAspectRatio` (each tied by its global among 48 names), `5098a0` `CWeaponInfo::GetWeaponRange`, `509900`-`509920`
  `CTimeCycle::GetWaterRed/Green/Blue` (tied by their `m_CurrentColours` offsets), `509930`
  `CTaskSimpleDuck::GetIsAborting`, `5099c0` `CVehicleModelInfo::GetFrontSeatPosn`.
- Ten that newly accepted code made placeable: `4071c0` streaming.cpp, `4383a0` cheat.cpp, `4411e0` gamelogic.cpp,
  `46a3e0` script10.cpp, `49e600` fx.cpp, `4abb60` Events.cpp, `4b82a0` EventHandler.cpp, `4d37f0` AnimManager.cpp,
  `5827a0` Radar.cpp and `5db270` PC_PlantsMgr.cpp.

Each was tried from its file before `--accept`; only labels were written, no alias rows.

## Left

- `5096c0` (`_modff`, Camera.cpp's run): zsrv claimed it on #145 at 01:25.
- `420bc0`, `420bd0`: their references tie them to `CDraw::GetNearClipZ` and `GetFarClipZ`, and they sit in carctrl.cpp's
  run, but nothing calls them and carctrl.cpp emits neither, in either build, so there is no file to take them from.
  `420be0`-`420c30` (six `lea eax, [ecx+...]` getters, offsets 0xA4C to 0xB48) and `420d90` match nothing compiled.
- `653040`, `655e10` (TaskCollisionResponse.cpp, SalihOPP), TaskJumpFall.cpp's run (#261), the Audio units, and the
  copies in held issues (#13, #14, #15, #24, #42, #62, #67, #70, #94, #165, #224, #257, #264, #297, #300).
- 50 outside those: 41 whose name has its bytes in an unplaced slot of an earlier file's run (`420880`
  `CMatrix::GetUp` and `420890` `GetBoundBoxMin` among them), and 13 past a still-asm function of another unit bigger
  than 32 bytes (script.cpp's run past PedGroup.cpp's 463610, Stats.cpp's past Ropes.cpp's 558de0, and others), some
  both.
