# Most of the COMDATs from another object are a few functions defined in the wrong file

Family: tools

**Symptom:** `link7.py --compare` says 1,379 of 16,174 .text COMDATs would come, under LINK 7.0, from an object whose
run of code isn't where the original has them (#3751). Listed one by one (its `source_order` with each name, our first
owner, and the object whose run the address falls in), 624 have the same object on both sides, and 765 fall in
TaskBasic.cpp's run, nearly all of them TaskBasic.cpp's own copies. The count takes an object's run as the span of its
own functions (not COMDAT selection 2). One function filed in a file whose run is elsewhere stretches that span across
other objects, and every COMDAT of the objects next to it gets counted. TaskCar.cpp defines CTaskComplexLeaveCarAndDie's
constructor, Clone and GetTaskType out of line (62f1a0 to 62f240, just ahead of TaskBasic.cpp's first function), so
TaskCar.cpp's span runs from 62f1a0 to 645420 and covers TaskBasic.cpp's. Pad.cpp's UserTrackSkipButtonJustPressed
(4e7f20, in AERadioTrackManager.cpp's run) does the same for Pad.cpp's 124. So do boat.cpp's
CVehicle::GetHeightAboveRoad (6d63f0, in Vehicle.cpp's run), clouds.cpp's RenderHorizon and
IsEnvirinmentMappingSupprted (5d8870, in CustomCarEnvMapPipeline.cpp's), fxPrim.cpp's FxPrimBP_c::Load (5c2010, in
fxLoad.cpp's) and AEGlobalWeaponAudioEntity.cpp's constructor and destructor (5075b0, 506c50, in AudioEngine.cpp's).
`strays`: an object's own functions that another object's own functions separate from its main run.

Most of them were put out of line on purpose, so that ld would place the copy where the original has it. Comments say
so: "not inline here, as Android's is", "inline in Android's header, out of line here". Under LINK that's the wrong
object, as a COMDAT comes from the first object that has it. Android's text says where each belongs: an inline in the
header (CAEGlobalWeaponAudioEntity's, CTaskComplexLeaveCarAndDie's, CVehicle::GetHeightAboveRoad) or a definition in
another .cpp (FxPrimBP_c::Load is fxLoad.cpp's). The original's data agrees: the vtables the moved code brings with it
(`??_7CAEGlobalWeaponAudioEntity@@6B@`, `??_7CAEWeaponAudioEntity@@6B@`, `??_7CAEAudioEntity@@6B@`) sit among
AudioEngine.cpp's vtables in config/data/ (862e48 to 862e68), and FxPrimBP_c::Load's `__real@46fffe00` and its `%s %f
...` string sit among fxLoad.cpp's strings (86b2c0).

**Try:** list the strays first, as each one is worth a whole object's copies. Put each where Android has it, and read
config/data/'s neighbours of the data it brings (vtables, constants, strings) to confirm the object. Move its rows
(config/matched/, the data rows the object no longer defines, its labels) to the object that now emits it. build.py
stops with `isn't in a data section` for a data row whose object lost it. AEGlobalWeaponAudioEntity, GetHeightAboveRoad
(an `inline` definition in Vehicle.cpp, the class's own file, as Vehicle.h has no CModelInfo) and FxPrimBP_c::Load take
the count from 1,379 to 1,224 with no byte changed.

Two side effects:
- CAudioEngine's destructor, which inlines the member's now-inline destructor, comes out after the file's other
  functions (one more out of place). The original has the destructor's copy at 506c50 right before it (506cd0).
- CTaskComplexLeaveCarAndDie's three, inline as Android's in TaskCar.h, keep TaskBasic.cpp's and TaskCar.cpp's bytes.
  But they flip Camera.cpp's count-fragile Process_DW_HeliChaseCam (51a740): `count-windows.py --only Camera.cpp`
  then matches it only from -16 to -5, and 51b850 has a hole at -12. That needs a backed payment of 5 to 11 symbols
  in what Camera.cpp reads, which header-pool.py doesn't offer in TaskCar.h (one `add`), so it's left. Pad.h's
  UserTrackSkipButtonJustPressed (PC only, no Android text) reaches six fragile units.
