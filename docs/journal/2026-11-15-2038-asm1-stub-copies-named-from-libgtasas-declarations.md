# 2026-11-15: three of the asm-only stubs named from libGTASA's declarations (asm1)

**Done:** three of the 113 game functions still linked from asm with no source, each an inline accessor's out-of-line
copy whose name is in libGTASA's DWARF but not in Android's text (docs/symptoms/2026-11-15-2038-*):

- 618cf0 `CGenericGameStorage::GetSlotSaveDatePC` (GenericGameStorage.h:204). libGTASA inlines it into
  `GetSavedGameDateAndTime` (GenericGameStorage.cpp:109), so that now calls it; Android's text reads the array.
- 619020 `CGenericGameStorage::GetSlotPC` (GenericGameStorage.h:202, `int32 *`). PCSave.cpp's two `ms_Slots` writes use
  it, as its `ms_SlotFileName` accesses already use `GetSlotFileNamePC` (the copy after it).
- 470090 `CPedIntelligence::GetRecordedEventForScript` (PedIntelligence.h:1480, `uint8`), `m_iHighestPriorityEventType`'s
  getter, used by script11.cpp's COMMAND_GET_CHAR_HIGHEST_PRIORITY_EVENT. Its body in PedIntelligence.h adds two symbols
  ahead of PedGroup.cpp's `AllocateDefaultTasks` (5f8180, `CTaskComplexSequence`'s constructor from 7 to 9 mod 64) and
  fails it, so the inline body is defined in script11.cpp, the only file that uses it, and the header keeps the
  declaration. The friend `CRunningScript` stays (it doesn't count as a symbol either way).

**Left, with what was checked:**

- 4eef40 (AESoundManager.cpp): `CAESound::GetRollOffFactor`, by its offset and the header order of the copies around it
  (GetSoundID, GetpAudioEntity, it, GetDistanceFromCamera), and libGTASA inlines it into `CalculateVolume`. Calling it
  there (plain, bracketed, with Android's `Distance` local, with Android's operand order) loads the divisor ahead of the
  `fsqrt` where the original divides by the member in memory: 73 to 79 bytes off. No other user in the file.
- 720f90 (specialfx.cpp): an empty implicit constructor between `CCheckpoint`'s and `user3dMarkers`' copies, which is
  where Android defines `CLightFx CLightFxs::m_aLightFxArray[32]`; PC has no CLightFxs anywhere.
- 5eccb0 (PedAttractor.cpp): `std::vector`'s `_Xlen` and `_Buy` in one asm file; std:: copies are left alone.
- 404a10 (IplStore.cpp): CRect's default constructor's bytes, after `CPool<IplDef>`'s copies. IplStore.cpp's
  `CPool<IplDef>` constructor (405900) constructs nothing, and libGTASA's CU uses only CRect's four-argument constructor.
- 5b2ab0 (ColAccel.cpp): `CColAccelItem`'s implicit constructor's shape (CBoundingBox's, then `this`), but PC's
  `startCache` allocates no CColAccelItem array (Android's does).
- 747130, 747140, 747150 (osw.cpp): WM_KEY lParam helpers (bit 24, byte 2, `& ~bit 29`), with no `and 0DFFFFFFFh` or
  inlined use anywhere in osw.cpp's code, and nothing in libGTASA. 7467d0 and 746800 are a checksum and its
  `__asm`-built caller, PC-only, with no name anywhere.
- 585fe0 (Radar.cpp): libGTASA's empty `CRadar::SetRadarMarkerState` sits between SetEntityBlip and ClearBlipForEntity;
  PC's order there is different (585fe0 is after Draw3dMarkers), so nothing ties the two.
- Camera.cpp's 50e390-50e3d0: libGTASA has only `Process_BehindCar` between DoAverageOnVector and
  ShouldPedControlsBeRelative, PC five (three `ret 10h`), so which one is still open.
- PlayerPed.cpp 6096f0/609700: libGTASA has `GetButtonSprintResults` in that slot, which takes an argument and isn't
  constant. MemoryMgr.cpp's 72f380-72f3a0, Pad.cpp's four and AEAudioHardwarePC.cpp's three are PC-only code with no
  declaration in libGTASA's classes.
- The static initialisers (84e110, 84f9a0-84fa40, 850dd0-850e70): statinit's reading stands; 850dd0's block stores
  between Ped.cpp's last `.bss` (`aTempPedColPts`, ending at c09828) and PedAttractor.cpp's first, so its file has no
  other `.bss` and no code.
- The rest (the bare `ret`s, `mov eax, ecx` and constant returns among copies): libGTASA's CUs have no unemitted
  declaration with a fitting body (the scans under How).

**How:** scratchpad/asm1/subprogs.py writes every libGTASA subprogram (CU, class, name, decl file:line, inline,
specification or abstract origin, pc range, type) in 17 s; cufuncs.py lists a CU's functions in address order, and
missing.py / tiny.py a CU's inlined declarations and tiny functions that our object (llvm-nm) doesn't define.

**Next:** GetRollOffFactor's user: a form of `CalculateVolume` that calls it and keeps the memory divisor.
