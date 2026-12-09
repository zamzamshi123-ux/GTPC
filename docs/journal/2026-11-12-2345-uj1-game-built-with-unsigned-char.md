# 2026-11-12: uj1, the game built with `/J`

**Done:** took the maintainer's `/J` commit (`GAME_FLAGS = ["/J"]` in tools/build.py, game files only; RenderWare stays
on VC6 without it) onto main and made the build match with it.

- The one difference `/J` made was `CEventHandler::ComputePotentialPedCollideResponse` (4c2610; the build's 0xc1bd4 is a
  file offset, 4c27d4): its `"CompPotPedCollResp"` literal moved from 47 to 57 mod 64, into the 55-63 window that swaps
  its two task pointer loads. The +10 is XUTILITY's `const char *` `lexicographical_compare`, which only `_CHAR_UNSIGNED`
  declares, read through PedAttractor.h's `<vector>` (docs/symptoms/2026-11-12-2326-*).
- Fix: `#include "../Audio/PC/GlobalSpeechContexts.h"` right after `EventHandler.h`, where Android's EventHandler.cpp has
  it, and the speech contexts by name as Android writes them (they were numbers with the names in comments). The
  literal is at 49 mod 64 on main after #2088: 5 symbols of room up, 49 down. No pad.
- 403de0 matches as Building.cpp's `___dummy` with `#include <locale.h>` there. Its functions.csv row stays `sub_403DE0`,
  as the other CRT inline copies' rows do (`sub_41BCC0` for carai.cpp's `_cosf`, and so on).
- `/J` let 28 functions take Android's form, all checked by try-func and the build:

| Function | Was | Now |
|---|---|---|
| `RsSetModelTexturePath`, `RsLoadPresetViews` (skeleton.cpp) | `(RwUInt8)` casts, FAKEMATCH #859 | no cast |
| `CFileLoader::LoadLine` (both, 536f80, 536fe0) | `(uint8)` casts, FAKEMATCH #900 | no cast |
| `CPopulation::FindPedRaceFromName` (5b6d40) | `uint8 CharToInspect`, FAKEMATCH #900 | `char`, as the DWARF has |
| `CRunningScript::ProcessCommands500To599`, `900To999` (2), `1100To1199` | `(UInt8)` casts, FAKEMATCH #900 | no cast |
| `CCutsceneMgr::LoadCutsceneData_preload` (5b05a0) | `(UInt8)` casts, FAKEMATCH #887's first part | no cast |
| `CTheZones::CreateZone` (5728a0) | `(UInt8)` casts, FAKEMATCH #619's CreateZone part | no cast |
| `CKeyGen::GetUppercaseKey` (53cf30) | `toupper((uint8)*pString)` | `toupper(*pString)` |
| `CVehicleModelInfo::LoadVehicleColours` (5b6890) | `(uint8)` cast | no cast |
| `sub_4c9360` (VehicleModelInfo.cpp) | `isdigit((uint8)...)` | no cast |
| `CFont::ParseToken` (718f00) | `switch ((uint8)*pCharacters)` | no cast |
| `CommandLineToArgv` (osw.cpp, 746480) | `(RwUInt8)` casts | no cast |
| `strcmpIgnoringDigits` (4cde90) | `uint8 a, b` | `char`, as Android |
| `CTaskSimpleFight::GetHitLevel` (5bd360) | `uint8 FirstChar` | `char` |
| `CMatrix::ConvertToEulerAngles`, `ConvertFromEulerAngles` | `static const unsigned char EulSafe[]`, `EulNext[]` | Android's `#define`d strings |
| `CDate::PopulateDateFields` (618e30) | `const UInt8 &` | Android's `const char &` |
| `CText::GetUpperCase`, `GxtCharToAscii`, `GxtCharToAsciiForSaveLoad` | `unsigned char` local and pointers | Android's `C` and `char *` |
| `GxtCharMakeUpperCase`, `MakeUpperCase`, `MakeLowerCase` (font.cpp) | `UInt8 *` pointers | Android's form |

**Learned:** the brief's 4c1bd4 was the file offset of the difference (VA 4c27d4). The pads (Stats #1259, PedGroup #1602,
Init_overlay #1600, train #1204, Camera.cpp's `gHandShaker`) don't move at `/J`: none of those files reads a C++ library
header, and their symbol numbers are the same with and without it (`gHandShaker` is at 61 mod 64 after #2088). Two drafts
already match with or without `/J`, `CVehicle::DoSunGlare` (6dd6f0) and `CWaterLevel::CalculateWavesForCoordinate`
(6e6ef0), so `/J` isn't why.

**Decided:** #859, #900 and #619 (its other half went in #1998) close with this; #887 stays open for its
`else bFoundExtraCol = false`.

**Next:** the rule "char is signed here" in the agents' brief needs to say it's unsigned now.
