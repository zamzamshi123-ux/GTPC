# 2026-11-23: unc, the inlines the original never called (#3901)

**Job:** lnk5's 19 functions LINK keeps that the original hasn't (#3901): for each unit that calls an inline the
original has no copy of, the form the original had instead; and the ten FAKEMATCH helpers the same proof rules out as
functions.

## Notes as I go

- A plain `static` function (not `inline`) that cl 13 inlines everywhere is written out too (scratch unit: `static
  float H(float)` called once, `?H@@YAMM@Z` in the object). Only a macro or the body written at the call leaves no
  copy, so an invented helper can't be kept by dropping its `inline`.
- `GetCurrentTime`: 22 objects write out `?GetCurrentTime@CAnimBlendAssociation@@QAEMXZ` (AnimBlendAssociation,
  AnimBlendUpdate, AnimManager, script8, script11, Entity, EventHandler, Ped, PlayerPed, nine Task units, Bike, Bmx,
  Weapon), lnk5's three being the first objects. Only replay.cpp's (which sees windows.h through Camera.h, Pad.h and
  controllerconfig.h before AnimBlendAssociation.h) is named `GetTickCount`, and the original's one copy (45b0a0) is
  that one. So every one of those units of the original saw windows.h before AnimBlendAssociation.h, or didn't call
  it: an include question (the precompiled header's, or a common header's), not 22 call sites. Left for hdr.
- CustomPipeRenderCB's bEnvMap2 (#3470): the original tests the flag as `mov edx, flags; shr edx, 7; test dl, 1`.
  Written in place, `(geometryFlags & rpGEOMETRYTEXTURED2) ? true : false` and `(bool)(geometryFlags &
  rpGEOMETRYTEXTURED2)` both match; `!= 0`, the bare `&`, `(geometryFlags >> 7) & 1` and the callback's own `flags &
  rxGEOMETRY_TEXTURED2` don't.

## Are the copies really not there? (asked by the maintainer)

Checked again on its own, not taken from lnk5:
- *By the body:* each copy our objects write out, its relocations masked and the padding stripped, searched for over
  the original's whole `.text` (scratch `bodysearch.py`). No hits at all for SetCamDirectlyBehind, GetFunctionKeyJustDown,
  GetLeftArrow, GetHeight, ReduceVehicleDamage, ScaleAllForced, Sin/CosTabelInTableUnits, H, IsGeometryFlagSet,
  KeyFramesInBlock and rwD3D9RasterGetTopRaster. The short bodies hit other functions with the same bytes, none where
  the copy would be (after the first calling object's own code): GetID's `mov eax, [ecx+1c]; ret` 12 accessors of
  streaming, Events, EventHandler, VehicleModelInfo, Entity and three Task units, none in the audio code; const
  GetRight's `mov eax, ecx; ret` 136, the one in its callers' files Automobile.cpp's non-const GetRight (41bd00, placed); KeepIt's `mov eax, [esp+4]; ret` 30, plugin constructors and the like;
  LoadDataFromWorkBuffer's is a `jmp`, and no function anywhere is a `jmp` to _LoadDataFromWorkBuffer (5d1300).
  GetCurrentTime's one hit is replay.cpp's 45b0a0 (lnk5's).
- *Two hits are real functions with the same body:* DotProductUnbracketed's is Vector.h's `DotProduct` (40fdb0,
  ColSphere.cpp's copy) and CosTabelUnbracketed's is `CMaths::CosTabel`'s radians body (4a1360, fxEmitter.cpp's). The
  brackets only change the code where they're inlined. So WaterLevel.cpp calling the real CosTabel and Automobile.cpp
  the real DotProduct is what the image allows (their copies are duplicates of the first object's), and no helper.
- *By another body:* a copy compiled from some other text would still be a function of the original's `.text`. Every
  one of the game's functions there is matched now: of functions.csv's rows below the funclets that have no row in
  config/matched, all 3222 are libraries' (D3DX, the C runtime, libpng/zlib, libjpeg, QuickTime, the import thunks,
  HASP4, dinput8). So the only place left for a copy is a function we already compile under another name; the files'
  small functions (Camera.cpp's inline copies at 5096c0-509a20 among them) are all named accessors, none of them these.

## The call sites

| inline | units | now | evidence |
|-|-|-|-|
| `CCamera::SetCamDirectlyBehind` | Camera.cpp (9), Init_overlay.cpp | written out at 8 of Camera.cpp's 9 and Init_overlay.cpp's, as RotCamIfInFrontCar and the CamOnAString setter already were; Process_FollowPed_SA keeps its two calls | written out there, a Magnitude at +754 sums its squares in another order (19 bytes), whatever the form (plain at both, the inline's `if` at both or one, 1 to 4 more locals); the `if` form at the first and the call at the second matches, so it's the two calls' count, not their code |
| `CPad::GetFunctionKeyJustDown` | Pad.cpp | written out, as the ascii keys' loop above it is | matches |
| `CPad::GetLeftArrow` | Frontend_PC.cpp | `CPad::GetPad(0)->NewKeyState.kLEFT`, as the right arrow is and as ControllerConfig.cpp reads the keys | matches; the inline in the file is gone |
| `CFont::GetHeight` | font.cpp (3) | written out | matches at all three, bracketed or not |
| `CGenericGameStorage::LoadDataFromWorkBuffer` | GenericGameStorage_overlap.cpp, savegame_overlay.cpp | 5d1300 itself, as SaveDataToWorkBuffer (5d1270) is, no `_LoadDataFromWorkBuffer`; the callers are Android's text | no copy and no `jmp` to 5d1300 anywhere; same bytes |
| `CVehicle::ReduceVehicleDamage` | Automobile.cpp, Vehicle.cpp | the halving written out, as boat.cpp and Bike.cpp have it | matches; the uncalled body stays in Vehicle.h (taking it away moves 5bd830 and 5f8180, 4 and 9 bytes) |
| `CAnimBlendAssociation::GetCurrentTime` | 22 units | left | an include question (above) |
| `CAEDataStream::GetID` | AEVorbisDecoder.cpp, AEWMADecoder.cpp | left | the three decoders' GetStreamID (AEWaveDecoder.cpp's 503280 too, still asm) read `m_ID` in place, which needs the member accessible; whether PC's class had it public or friends isn't known |
| `CMatrix::GetRight` const | TaskCarUtils.cpp, TaskCollisionResponse.cpp, Automobile.cpp, Vehicle.cpp | left | the original has the const GetForward (4abb60), GetUp (411a70) and GetTranslate (4a1390) and the non-const GetRight (41bd00), but no const GetRight: those units' calls on const matrices went another way; dozens of sites |

## The FAKEMATCH helpers

| helper | issue | outcome |
|-|-|-|
| `IsGeometryFlagSet` | #3470 | gone: `(geometryFlags & rpGEOMETRYTEXTURED2) ? true : false` in place, the bool conversion's known `shr; test dl, 1` ([11-13-1456](../symptoms/2026-11-13-1456-a-flag-test-as-a-bool-gives-a-bitfields-byte-read.md)); closes the issue |
| GetLeftArrow's twin | #811 | gone with GetLeftArrow: both arrows read through GetPad(0), as ControllerConfig.cpp reads keys, and the original called no inline for either; closes the issue |
| `KeyFramesInBlock` | #3258 | left: `GetAnimSequence(0)->IsFlagSet(...)` matches but the DWARF has no GetAnimSequence at 338; `IsFlagSet(...) ? true : false` and the mask's `?:` match but are text nothing backs |
| `H` | #2834 | left: `0.5f * (...)` and a `(float)` cast of the sum both 733 bytes off |
| `ScaleAllForced` | #2781 | left: the loop written out at the two calls, with or without the references, 2180 bytes off |
| `Sin/CosTabelInTableUnits`, `CosTabelUnbracketed` | #2968 | left: DrawCircleAtNearClip matches with the table lookups in place, but a call of the real CMaths functions against another header is just as possible (above), so that's another unbacked form |
| `DotProductUnbracketed` | #1985 | left: nothing new |
| `KeepIt` | #2970 | left: nothing new |
| `rwD3D9RasterGetTopRaster` | #2892 | left: nothing new |

## Measured

`link7.py --emulate-order --compare`, on cba3f7108 / this branch: `.text` 0x60a2d / 0x609d1 bytes in place (9.06% /
9.05%), the first that isn't at 4207a0 (carctrl.cpp's) both times, so the drift starts before any of these; `.text`
bytes equal 12.74% / 12.93%. `.rdata` 15.21%, `.data` 73.12% and the rest unchanged. Of lnk5's 19 functions the
original hasn't, 6 are gone (GetFunctionKeyJustDown, GetLeftArrow, GetHeight, LoadDataFromWorkBuffer,
ReduceVehicleDamage, IsGeometryFlagSet) and SetCamDirectlyBehind is Camera.cpp's only. No reorder.py run: no
function moved within its unit (the write-outs change no definition order).

## Learned

- A missing copy rules out a name, not a body: check that the body isn't another function's copy (CosTabel's,
  DotProduct's) before calling the helper's whole text unbacked (added to lnk5's symptom).
- Every game function of the original's `.text` is matched now, so a missing copy can't hide among the asm.
- Writing an inline out can cost the function its count even with the same code (Process_FollowPed_SA), and taking
  an uncalled inline's body out of a shared header costs the count-fragile units (Vehicle.h's ReduceVehicleDamage).

## Next

- Process_FollowPed_SA's two SetCamDirectlyBehind calls: the count they keep, paid with something backed.
- GetCurrentTime's 22 units: the include that put windows.h ahead of AnimBlendAssociation.h (hdr's precompiled header?).
- CAEDataStream::GetID: how PC's decoders could read `m_ID`.
- const CMatrix::GetRight in four units, and the five helpers left.
