# A reference accessor of a global object leaves no inlined record, so only the columns' shift shows it

Family: calls

**Symptom:** our text reads a protected or private member of a global object, such as `TheCamera.m_cameraMatrix`,
`TheCamera.m_viewMatrix` or `CVehicleModelInfo::ms_vehicleColourTable[i]`. libGTASA has no inlined-call record for an
accessor on that line. Android's text reads the member too, and its headers make the reader a friend. Android's
`Camera.h` says the occlusion functions "read m_viewMatrix too", and its `VehicleModelInfo.h` says CMenuSystem's grid
menus read the table directly, with "no GetVehicleColour inline there".

**Why:** an accessor that returns a reference to a member of a global object is only an address. clang folds that
address into the load that uses it, so the accessor keeps no instruction and no inlined scope. That is
[11-23-1130](2026-11-23-1130-an-accessor-whose-only-instruction-clang-reuses-leaves-no-inlined-record-so-its-absence-doesnt-rule-the-call-out.md)'s
mechanism. So the DWARF can't tell the accessor from the member read. But the accessor's name is a different length
from the member's, and every column to the right of it on that row moves by the difference.

**Try:** count the row's columns for both spellings. acc (#3950) changed three functions this way, all with the same
bytes, and an r15c splice of the accessor gave libGTASA's columns in each:

- `CWeather::RenderRainStreaks` (weather.cpp:813-817). libGTASA's row 1603 has `=` at :13, `+` at :41, `.x` at :78,
  `*` at :80 and `+` at :87. Three tabs in, `xCoor[i] = TheCamera.GetPosition().x + TheCamera.GetMatrix().GetForward().x
  * 6.0f +` gives exactly those. `m_cameraMatrix` is three characters longer than `GetMatrix()`, so the member would
  put the last three at 81, 83 and 90. Rows 1604 and 1605 also have :78, :80 and :87.
- occlusion.cpp's two `CalcScreenCoors` (:51, :73) and `COccluder::ProcessLineSegment` (:259-274). Row 68 has :11 and
  :39. One tab in, `*pResult = TheCamera.GetViewMatrix() * In;` puts the `=` at 11 and the `*` at 39, and
  `m_viewMatrix` would put the `*` at 36. Row 821 has :50, :52, :74 and :76. Two tabs in, `Diff1 =
  CMaths::Abs((TheCamera.GetViewMatrix() * gOccluderCoors[Pnt1]).z - 1.1f);` gives the `*`, `gOccluderCoors`, the `z`
  and the `-` there, and the member would give 47, 49, 71 and 73. Camera.h declares `GetViewMatrix` with no body, so
  acc gave occlusion.cpp the same file-local inline body as Sprite.cpp. aud35 (#3963) tagged that body FAKEMATCH
  (#3962), because an inline body belongs in its class's own .h or .cpp. It kept the six reads, and found the same
  columns on rows 93, 822, 837 and 838.
- `CMenuSystem::DisplayGridMenu` (MenuSystem.cpp:524). Row 675 is :53, :17, :17. Three tabs in, `RwRGBA col =
  CVehicleModelInfo::GetVehicleColour(MenuNumber[id]->CarColsNum[colour_count]);` starts the call at 17 and the
  argument at 53. `ms_vehicleColourTable[` is five characters longer than `GetVehicleColour(`, so the member puts the
  index at 58.

Android's friend comments are wrong at these sites. Check the members' access levels first
([11-21-0401](2026-11-21-0401-dw-at-accessibility-gives-the-access-section-of-a-declaration-nothing-defines.md)).
`m_cameraMatrix` (Camera.h:691) and `m_viewMatrix` (693) are `DW_ACCESS_protected`. `ms_vehicleColourTable` has no
attribute in a `DW_TAG_class_type`, so it is private. Where no column lies to the right of the member, as at 101 of
the `m_cameraMatrix` sites, nothing shows its length, so those sites stay as they are.

acc also took back the member read that
[11-14-2039](2026-11-14-2039-a-reference-getter-leaves-no-inlined-entry-in-libgtasas-dwarf.md) (folded) landed in
`CPointLights::RenderFogEffect` (7002d0). `TestColPoint.m_vecPosition` is private, and Android's from-source text has
`GetPosition().z`. On current main the getter gives the same bytes, so the line is `WorldCoors.z =
TestColPoint.GetPosition().z + 1.3f;` again (PointLights.cpp:298).
