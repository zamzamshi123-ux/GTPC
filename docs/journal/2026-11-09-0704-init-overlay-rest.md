# 2026-11-09: Init_overlay.cpp's free functions (#215)

**Done:** 27 of the 33 functions left in #215 match, plus `LoadDefaultDecisionMaker` (5bf400, filed under
PedIntelligence.cpp but Android's Init_overlay.cpp function) so that its inlined `Set*DecisionMaker` copies are emitted
here. `CCamera::Init` needed 30 members declared in `Camera.h` and `CCamera` padded to its 0xd78 bytes (the size its
memset clears). `CTempColModels::Initialise` matched as Android writes it. Four placeholders at 5bfb40-5c0230 are
`FurnitureManager_c`'s functions, written in InteriorInit_overlay.cpp where Android has them; `GetSubGroupId` is a draft,
and so is `CTimeCycle::Initialise`.

**Learned:** PC's versions differ from Android's in small ways each: an if chain where Android switches
(`LoadWeaponData`'s skill levels), the comment-skipping loop as a `for` with two calls, the line tests in the other order,
`def_brightness_pal` in stream.ini, `CReplay::Init` and `dummy_730AC0(0)` calls, `GetHitLevel` comparing characters with
multi-character constants. The new symptom files have the order and loop ones. `currentPopcycleGroup` failed the name
check for `CPopCycle::m_nCurrentZoneType`, so the label is now its Itanium name across asm/.

**Next:** `cHandlingDataMgr::LoadHandlingData` (5bd830) is PC-shaped (an if chain on the first character, a `pow` call,
no aligned frame), and the `CVehicleAnimGroup` copies at 5bd420-5bd4c0 (constructor, `operator=`, `CVehicleAnimGroupData::Set`)
only come out once it's written. `GetSubGroupId` needs cl to share each return value's block with the last test that
returns it; `CTimeCycle::Initialise` needs the original's three loop counters and local layout.
