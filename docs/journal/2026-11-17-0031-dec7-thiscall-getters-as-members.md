# 2026-11-17: nine of the last thiscall getters, as members of their classes (dec7)

**Done:** nine of the 13 game getters and setters left in asm because each needs a member in its class (scratchpad's
left.txt; Camera.cpp's 509860-5098e0 are cam6's). Each is a member of the class whose fields its bytes read, with its
placeholder name, as all are PC only or missing from libGTASA, and nothing in the exe calls them: FAKEMATCH #2977. The
full build matched after each header change.

| Address | Class, where | How it's emitted |
|---|---|---|
| 4d7880 | `CAEAudioHardware::sub_4D7880` (`m_nDA8`), AEAudioHardware.h inline | AEAudioChannel.cpp's two `== 1` EAX checks call it |
| 4d8380, 4d8390 | `CAETrackLoader::sub_4D8380`/`sub_4D8390` (`m_bStreamsOnDvd`, `m_pDvdGamePath[0]`), AEMP3BankLoader.h inlines | CAEAudioHardware's IsStreamingFromDVD and GetDVDDriveLetter return them |
| 4d83b0 | `CUserTracksStuff::sub_4D83B0` (the scan state, cleared at 2 or 3), AEAudioHardwarePC.cpp's local class | Initialise's scan loop |
| 4e7f60, 4e7f70 | `CUserTracksStuff::sub_4E7F60`/`sub_4E7F70` (`m_nNumTracks` at 6, as UserTracks.cpp has it, and `> 0`), AERadioTrackManager.cpp's local class | RetuneRadio and CheckForStationRetune test the second, which calls the first; they replace the `unk_b6b976` extern and its alias |
| 52d1b0 | `CMenuManager::sub_52D1B0` (`m_field5c ? true : false`), Frontend.h inline | ControllerConfig.cpp's three `!m_field5c` tests |
| 53fb60, 541320 | `CPad::sub_53FB60` (`Phase == 11 ? true : false`, Android's PAD_PHASE_END) and `sub_541320` (`AverageWeapon / AverageEntries`), body-less in Pad.h, defined at the end of Pad.cpp | Pad.cpp's own definitions, between StopShaking/GetPad and after ResetAverageWeapon; libGTASA has neither |

**Left, with why:**

- 492c80 is `CWeaponInfo::IsThrowWeapon` (declared, never defined, in libGTASA's WeaponInfo.h:351), and
  `return IsWeaponFlagSet(WEAPONINFO_THROW);` called from COMMAND_TASK_SHOOT_AT_COORD matches it and its caller, but
  any declaration in WeaponInfo.h fails PedGroup.cpp's 5f8180 (in-class +3, body-less +1; symptom 2026-11-17-0031).
  Taken back out.
- 5b2ab0 is `CColAccelItem`'s implicit constructor's shape, but nothing in PC's ColAccel.cpp constructs one (its
  startCache stops before Android's `new CColAccelItem[]`), and libGTASA's ColAccel functions have no such local.
- 59b890 (Matrix.cpp) and 70f990 (StencilShadows.cpp), `mov eax, ecx; ret`: nothing says whose. 59b890 sits between
  ForceUpVector and CheckIntegrity, where libGTASA has nothing; CMatrix's `GetRight()` has those bytes, but it's already
  an inline everyone uses, so that would say nothing.

**Decided:** Frontend.cpp's two media-scan loops have the same read-and-clear as 4d83b0 written out. They were left
alone: the copy is AEAudioHardwarePC.cpp's (the earlier file) either way, and nothing shows whether Frontend.cpp called
it.

**Next:** 492c80 when WeaponInfo.h can pay for one declaration.
