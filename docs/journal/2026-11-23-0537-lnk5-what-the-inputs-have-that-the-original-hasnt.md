# 2026-11-23: lnk5, what the inputs have or lack that the original's didn't (#3736)

**Job:** lnk4's kinds that aren't asm/'s data or function order: the functions cl writes out that the original
hasn't, the 4 bytes at 859c5c, AEUserRadioTrackManager.cpp's GUID order, and the IAT's last 7 slots.

**Measured** (`link7.py --emulate-order --compare`'s section_drift, on 73a51dc49's objects / this PR):

| section | bytes in place, first that isn't |
|-|-|
| .text | 5.32% from 4207a0 / 9.06% from 4207a0 |
| .rdata (the IAT apart) | 15.12% from 859c60 (replay.cpp's `replay.rep`) / 15.21% from 859f2c (asm/'s) |
| .data | 73.04% from 8d21f8 / the same |
| _rwcseg, _TEXT_HA, _rwdseg, .rsrc | 100% / 100% |
| IAT slots out of the dump's order | 7 / 2 |
| `.rdata` objects laid out as the original's | 319 of 335 / 322 of 335 |

**Done:**
- *AEUserRadioTrackManager.cpp's GUIDs:* cl's object already has wmsdkidl.h's 139 GUIDs in the original's order (the
  header's, last first, as 85f440-860178 is). config/data gave the 173 rows of 85f440-860178 to AEWMADecoder.cpp,
  whose selectany copies ld placed; LINK keeps the first object's, AEUserRadioTrackManager.cpp's, which
  `--emulate-order` then had no place for. The rows are AEUserRadioTrackManager.cpp's now (the object is laid out).
- *replay.cpp's 4 bytes:* nothing in the original points at 859c5c-859c60 and no item of replay.obj accounts for
  them; ld's row for `"GtaSA29"` was 12 bytes. The literal is `"GtaSA29\0"` in both users (9 bytes, aligned 4: any of
  9 to 12 gives the image), the row and alias renamed
  ([symptom](../symptoms/2026-11-23-0537-zeros-after-a-string-literal-that-nothing-points-at-are-the-literals-own.md)).
- *osw.cpp's GetWindowRect:* cl writes each function's new externals right after it, last used first, so an object
  asks for its imports in the order its functions come out
  ([symptom](../symptoms/2026-11-23-0537-cl-lists-a-functions-new-externals-after-it-last-used-first-so-the-iat-follows-function-order.md)).
  psGrabScreen (7452b0) was defined after psSelectDevice; defined after psTimer, with the d3d9.h declarations it
  uses, osw.cpp asks for GetWindowRect between MessageBoxA and ShowCursor, the original's order: 5 slots fixed.
- *CMaths::Clamp:* cl 13 writes out every inline function a unit calls, inlined or not (scratch units: in-class, free,
  static, `__forceinline`, template instances, local classes, an inline called only from another inline, the
  precompiled header's), and the original has the copies its units called. It has no Clamp anywhere, so none of its
  units called it
  ([symptom](../symptoms/2026-11-23-0537-cl-writes-out-every-inline-a-unit-calls-so-one-the-original-has-no-copy-of-was-never-called.md)).
  Camera.cpp's is the file's own `CLAMP` (Android's Camera.cpp macro), and carctrl.cpp's boat steering is two tests,
  lower bound first, tagged FAKEMATCH (#3901): Android's `MAX(AngleDiff, -0.5f); MIN(AngleDiff, 0.5f);` compares the
  other way round (other bytes).

**The 20 functions the original hasn't** (lnk4 counted 15 by another listing; lnk5's: each `.text` COMDAT LINK keeps,
from the first object in link7's order that has it, left `.unused` by the reference link, its name placed nowhere;
then the original's `.text` searched for its body, relocations masked). Every one is an inline written out:

| function | first object | why it has no copy in the original |
|-|-|-|
| `CMaths::Clamp` | carctrl.cpp, Camera.cpp | fixed (above) |
| `ScaleAllForced` | replay.cpp | FAKEMATCH helper (#2781) |
| `KeepIt` | Frontend.cpp | FAKEMATCH probe (#2970) |
| `SinTabelInTableUnits`, `CosTabelInTableUnits` | sprite2d.cpp | FAKEMATCH helpers (#2968) |
| `CosTabelUnbracketed` | WaterLevel.cpp | FAKEMATCH helper (#2968) |
| `H` | Shadows.cpp | FAKEMATCH helper (#2834) |
| `DotProductUnbracketed` | Automobile.cpp | FAKEMATCH helper (#1985) |
| `IsGeometryFlagSet` | CustomCarEnvMapPipeline.cpp | FAKEMATCH helper (#3470) |
| `CAnimBlendSequence::KeyFramesInBlock` | AnimBlendHierarchy.cpp | FAKEMATCH member (#3258) |
| `rwD3D9RasterGetTopRaster` | d3d9raster.c | FAKEMATCH helper (#2892) |
| `CCamera::SetCamDirectlyBehind` | Camera.cpp (and Init_overlay.cpp) | Camera.h's inline, as Android's (#3901) |
| `CPad::GetFunctionKeyJustDown` | Pad.cpp | Pad.h's PC inline (#3901) |
| `CPad::GetLeftArrow` | Frontend_PC.cpp | defined inline in the file (#3901) |
| `CFont::GetHeight` | font.cpp | font.h's PC inline; Android's is an out-of-line `GetHeight(bool)` (#3901) |
| `CAEDataStream::GetID` | AEVorbisDecoder.cpp (and AEWMADecoder.cpp) | AEDataStream.h's inline, as Android's (#3901) |
| `CGenericGameStorage::LoadDataFromWorkBuffer` | GenericGameStorage_overlap.cpp | a forwarding inline (#3901) |
| `CMatrix::GetRight` const | TaskCarUtils.cpp | the const accessor (#3901) |
| `CVehicle::ReduceVehicleDamage` | Automobile.cpp | Vehicle.h's PC inline (#3901) |
| `CAnimBlendAssociation::GetCurrentTime` | script11.cpp (and script8.cpp, AnimBlendAssociation.cpp) | the original's one copy is replay.cpp's (45b0a0), named `GetTickCount` by windows.h's macro (#3901) |

`_powf` in script11.cpp is the other kind (the original's copy is Init_overlay.cpp's, 46fff0).

**Left:**
- AEPCTrackLoader.cpp's `lstrcpyA` and `lstrcatA` (2 slots): its ReadTrackHeader comes out last, where the original
  has it fifth. Its `delete stream` inlines `??_GCAEDataStream`, whose IL cl's front end only writes at the end of the
  unit, so the function is held there; a `delete` of that class parsed earlier (an inline nothing calls, in a scratch
  unit) makes it come out in place, and in place (tried without the delete) the object asks for lstrcpyA, lstrcatA,
  lstrlenA, the original's order. What the original's unit had with such a delete isn't known: no header of
  Android's deletes a CAEDataStream.
- the 19 inlines above (0x210 bytes): each call site needs the form the original had.

**Learned:** see the three symptom files. Also: the pch symptom's "held for an inline" covers compiler-generated
functions too: a `delete` of a class inlines its scalar deleting destructor, which the front end writes at the end.

**Gates:** see the pull request.
