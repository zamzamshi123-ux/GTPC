# 2026-11-18: 744dc0's class isn't one Android has (fm-2950, notes only)

**Done:** looked for the class of `sub_744DC0` (osw.cpp, `mov al, [ecx]; ret`, FAKEMATCH #2950) from the evidence, and
found none that fits. The code stays as dec3 wrote it (2026-11-16-2217); the tag's comment now says what was ruled out.

**Learned:**

- Only three slots in the original's `.text` are `8a 01 c3` at a 16-byte start: 506d80
  (`CAEAmbienceTrackManager::DoesAmbienceTrackOverrideRadio`, AudioEngine.cpp), 53ed40
  (`CMousePointerStateHelper::GetLeftAndRightInverted`, Pad.cpp) and 744dc0. Since only the first file in link order
  keeps a COMDAT and identical bodies aren't folded, 744dc0 is a third, different inline.
- A scan of every class and struct in Android's headers (`X:\gtasa-android\src\Code`) whose first data member is one
  byte, for a `{ return <that member>; }` getter, finds getters only on polymorphic classes (offset 0 is the vtable there,
  so they're not this) and on four plain ones, all already placed: `DoesAmbienceTrackOverrideRadio` (506d80),
  `CColModel::GetLevel` (4102f0, ColStore.cpp), `CTimeInfo::GetTimeOn` (407320, streaming.cpp) and
  `CMousePointerStateHelper::GetLeftAndRightInverted` (53ed40). Classes osw.cpp uses whose first member is a byte
  (`CControllerConfigManager::m_bJoyJustInitialised`, `CAEAudioHardware::m_bInitialised`, `CMenuManager`'s 0x0,
  `CAudioEngine::m_bPlayingMissionCompleteTrack`) have no getter in Android, and their files come earlier in link order,
  so a getter those files used would have its copy there, not in osw.cpp's run. PC's osw.cpp reads
  `ControlsManager.m_bJoyJustInitialised` directly, as Android's does.
- Android's own `win/osw.cpp` is the mobile one: none of its member calls is a byte getter. Neither libGTASA nor an IDA
  database is on this machine (`deps/ida-android` isn't extracted), so libGTASA's DWARF for osw.cpp's inlined calls
  couldn't be read.
- Neighbours don't help: the copies around it are `CPad::GetAltJustDown`/`GetTabJustDown` (744d50, 744d90),
  `CLoadingScreen::IsActive` (744db0) and `CJoySticks::ClearJoyInfo` (744dd0), and Android's loadingscreen.h and win.h
  declare nothing with a byte getter next to those.

**Decided:** no variant was tried: without a class, any member form would invent its name (`__fastcall`, `bool` or
`unsigned char` returns give the same bytes and are no less made up). The tag stays.

**Next:** the class is a PC-only one whose inline getter osw.cpp (or a header only osw.cpp and later files include) is
the first to use. Reading libGTASA's DWARF or the PC IDA database for a name at 744dc0 is the remaining lead.
