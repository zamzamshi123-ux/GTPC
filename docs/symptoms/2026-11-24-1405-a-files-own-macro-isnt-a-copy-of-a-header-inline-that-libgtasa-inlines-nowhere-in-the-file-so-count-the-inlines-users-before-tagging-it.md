# A file's own macro isn't a copy of a header inline that libGTASA inlines nowhere in the file, so count the inline's users before tagging it

Family: calls

**Symptom:** a .cpp defines a small macro that does what a header inline does (`CLAMP` beside `CMaths::Clamp`, `SQR`
beside `CMaths::Sqr`), and the inline in its place changes the bytes. Under the 2026-11-24 ruling a copy of an inline
outside its header stays tagged, so mac (#4071) tagged Camera.cpp's `CLAMP` and VisibilityPlugins.cpp's `SQR`
`FAKEMATCH (#4061)`. With `CMaths::Clamp`, 51a740 and the other Process_DW_* cams that clamp differ. With
`CMaths::Sqr`, SetRenderWareCamera, RenderPedCB and VehicleVisibilityCB differ.

**Try:** before calling it a copy, count where libGTASA inlines the header's inline. Every inlined call is a
`DW_TAG_inlined_subroutine` whose `DW_AT_abstract_origin` names the inline, so a scan of `llvm-dwarfdump --debug-info`
lists the functions that used it. On aud34's cached dump (`~/.cache/gtasa-pc/fm/aud34/lib.info`, kit
`~/.cache/gtasa-pc/fm/doc45/kit/inlusers.py`):

- `_ZN6CMaths5ClampEfff` is inlined once in the whole .so, in `CAutomobile::ProcessControlInputs` (Automobile.cpp).
- `_ZN6CMaths3SqrEf` is inlined 31 times in 17 functions, all in Collision.cpp, Vehicle.cpp, Automobile.cpp, Bike.cpp,
  train.cpp, Object.cpp and AEAmbienceTrackManager.cpp.

Neither is inlined in any Camera.cpp or VisibilityPlugins.cpp function. Then check the other two kinds of evidence:

- libGTASA's rows put each site's expansion at a macro's single column. Process_DW_CamManCam's clamp has its divide
  and both compares at row 18046:19 of libGTASA's Camera.cpp. In SetRenderWareCamera each square's two multiplies share
  a column (rows 1509:21, 1512:38, 1513:28, 1514:27, 1517:23 and 1518:24 of its VisibilityPlugins.cpp).
- Android's file has the same macro from its first draft, so it isn't a PC-forms copy: Camera.cpp's `CLAMP` came in
  d68cace (2026-10-30) and VisibilityPlugins.cpp's `SQR` in f0e8800 (2026-10-20). Check with `git log -L`.

When all three hold, the macro is the file's own, not a stand-in for the inline. aud45 (#4074) turned both tags into
plain notes (Camera.cpp:116-121, VisibilityPlugins.cpp:27-30), and aud46 (#4079) re-checked them. PC has no
out-of-line `CMaths::Clamp` either (Camera.cpp's TargetInterFraction note).

A macro that takes the home's own name is different. BoneNode.cpp's `#undef DEGTORAD` and stdkey.c's `RtQuatNegate`
(stdkey.c:21) redefine a header macro, so they're variants whatever Android has, and both stay tagged; see
[11-24-1405 (macro brackets)](2026-11-24-1405-brackets-in-a-macro-body-stop-cl-13-folding-its-constant-into-a-later-multiply-so-a-bracket-variant-of-a-home-macro-can-be-what-the-bytes-need.md).
