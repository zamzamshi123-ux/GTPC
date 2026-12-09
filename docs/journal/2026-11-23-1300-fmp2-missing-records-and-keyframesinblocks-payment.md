# 2026-11-23: fmp2, the tags a missing inlined record decided, and KeyFramesInBlock's payment

**Job:** (1) every FAKEMATCH tag that rejected an accessor only because libGTASA's DWARF has no inlined record for it,
checked with the r15c both-ways object diff (docs/symptoms/2026-11-23-1130-*); (2) the FAKEMATCH issues last commented
before 2026-11-22; (3) #3258's KeyFramesInBlock, which needs a +1 next to AnimBlendSequence.h in the precompiled header.

## Notes as I go

### 1. The missing-record tags

Method: `line-diff.py --keep` twice on Android's own unit text (its file compiles as is, where ours spliced in needs
Android's FindPlayerVehicle overloads), once with Android's form and once with the accessor, then `llvm-dwarfdump
--debug-info`/`--debug-line` and `llvm-objdump -d` of the two `ours*.o`, paths masked. Grep of the tags: "no inlined",
"no record", "DWARF has no", "inlined only at". Four sites are accessors, all #3473:

| Site | Accessor | Code | Line table / DWARF |
|-|-|-|-|
| garages.cpp 2038 (libGTASA 867), CGarage::Update | `GetState()` as the first operand | same | a row at garages.h:202 and an inlined GetState at the line |
| garages.cpp 2240 (1112) | `SetBodyDirtLevel(0.0f)` | same | a row at Vehicle.h:593, an inlined SetBodyDirtLevel |
| AEVehicleAudioEntity.cpp 6713 (8984), ProcessBoatEngine | `CMaths::Min(...)` | same | the vmin's rows move to the Min's columns, an inlined Min |
| AESoundManager.cpp 782 (1083/1315), Service | `SetSoundReference(...)` | same | a row at AESoundManager.h:152, an inlined record |

Each accessor leaves an instruction of its own (GetState's load is the line's first read of State, as 858's load is only
on the bDeActivated path; the others are a store, a vmin and a store), so clang keeps its scope, and libGTASA's missing
record does contradict it. All four tags stand. The other "DWARF has no" tags are about locals (#3489, #2443, #2808),
not accessors.

The other way round, #2625's IsWeaponFlagSet in CCam::Process_AimWeapon (521500, Camera.cpp's three sites; Android's
Camera.cpp 1574, 1801, 1926): Android's `!(pWeaponInfo->m_nFlags & WEAPONINFO_AIMWITHARM)` and
`!pWeaponInfo->IsWeaponFlagSet(WEAPONINFO_AIMWITHARM)` give the same code and byte-identical `--debug-info` under
r15c: the accessor leaves no inlined record either, so the missing record isn't what tells them apart. The columns
do, and they fit neither: line-diff's `col` hunks put libGTASA's columns after the flag test at offset +18, +12 and
+18 (1574, 1801, 1926) from Android's text, against the line's first column's -4, and at +14, +8 and +14 with the
accessor (4 characters longer). The original's text ahead of those columns is longer than both, so the tag stays;
noted on #2625.

### 2. The issues last commented before 2026-11-22

Of the eleven (#2462, #2670, #2265, #3489, #3296, #3464, #3473, #3547, #3675, #3759, #3856), #3675 and #3759 are Task
and Peds code (another agent's now) and #3296 is the maintainer's summary. #2462, #2670 and #2265 are D3D9 driver code
with no Android text or libGTASA rows (VC6, or cl 13 with only 1.0's bytes): no new evidence source reaches them.
#3856 waits on symbols the SDK headers declare, which nothing records. Re-measured on 92b22fce0 (whole-file try-func,
files restored):
- Fire.cpp's CFireManager::Update (53af00, #3473): Android's `DotProduct(camToPt, TheCamera.GetForward())`, either
  argument order, still differs.
- Physical.cpp's CPhysical::ApplyScriptCollision (546ed0, #3473): Android's `vecColPt = *pVecColPos;` and one
  SetPosition after the if still differs.
- #3547 (ReportCollision's TRUE store): libGTASA's =1 starts at 0x3938f0, row 135:7, the `cmp r0, #1` of the second
  inner test's GetFrictionEffect result, which libGTASA files under line 135, not 128. No placement of a plain store
  tried here gives that; left as aud4 described it.

### 3. KeyFramesInBlock (#3258)

What declarations cost, measured with il-dump on PedGroup.cpp, is in the symptom
[11-23-1300](../symptoms/2026-11-23-1300-a-declaration-costs-one-plus-its-parameters-named-or-not-and-keyframesinblocks-plus-one-fits-anywhere-ahead-of-weather-h.md).
With the declaration gone (-1), a scratch `extern int` after each include of precompiled.h keeps every count-fragile
function from Timer.h through pointlights.h and breaks 4e6f60 from weather.h on. So the +1 can go anywhere ahead of
weather.h in the precompiled header, not only next to AnimBlendSequence.h.

What I looked for there, against libGTASA's dwarf-headers and Android's headers (Timer, Clock, FileMgr, Draw,
TxdStore, Pool, Streaming, LinkList, AnimBlendAssocGroup, AnimBlendSequence, AnimBlendHierarchy, AnimBlendKeyFrame,
AnimManager, CutsceneMgr, CompressedFloat, Maths, Vector, Quaternion, matrix, color, Renderer, specialfx,
pointlights): every name either declares that ours lacks is mobile-only or PC has none of it:
- CTxdStore's texture-database statics and SetTxd, CFileMgr's ReadBytes/Read_old (fmp found these);
- CGame::ProcessTidyUpMemory (Game.h is read by both failing units, not the precompiled header): PC's Game.cpp has
  no function of its size;
- CCollisionData::GetNoVectors/GetNoShadVectors: not among ColModel.cpp's PC functions (40f590 is
  CalculateTrianglePlanes, 40f640 GetShadTrianglePoint);
- CAEAudioHardware::GetActualNumberOfHardwareChannels: PC reads the DirectSound caps in Initialise;
- CWeather's Stored_* statics: nothing on PC or in Android's code reads them, so nothing shows PC has them;
- specialfx.h's reflection functions, Renderer.h's ConstructReflectionList: mobile.
The backed changes that do cost something are all positive: the DWARF's ABS_FLAG enum (+6) and CLightFxs in
specialfx.h (+13). With the removal they make +5, +12 or +18, and the fragile windows meet only at 0. No backed
negative change turned up: Android's unnamed parameters and forward declarations cost nothing. Not landed; the edit
fmp wrote down stays ready.

## Learned

- [11-23-1300](../symptoms/2026-11-23-1300-a-declaration-costs-one-plus-its-parameters-named-or-not-and-keyframesinblocks-plus-one-fits-anywhere-ahead-of-weather-h.md):
  a declaration costs 1 plus 1 per parameter, names free; a redeclaration pays again; a friend of an undeclared class
  only moves the class's symbol; KeyFramesInBlock's +1 fits anywhere ahead of weather.h.
- fmp's both-ways diff cuts both ways: for an accessor whose code is a test the caller's branch absorbs
  (IsWeaponFlagSet), the record is missing in both forms, and only the columns can decide.
- Android's own unit text compiles in line-diff (`--text` with a copy of Android's file, edited) where ours spliced
  into it doesn't (garages.cpp needs Android's FindPlayer* overloads): for a one-statement question it's the quicker
  both-ways test.

## Next

- #3258: one new parameterless PC-has-it declaration anywhere in the precompiled header ahead of weather.h pays
  KeyFramesInBlock. Or CLightFxs in specialfx.h (+13) with removals there of 12 symbols' worth that PC lacks:
  Streaming.h and Pool.h declare many functions nothing calls (AssertImageSize, CheckImageSize,
  EnableRequestListPurge, RequestCarRecording, SavePool, StoreInMem...), and any PC doesn't have would count, but each
  needs PC's code checked first.
