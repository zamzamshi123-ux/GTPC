# PedIntelligence.h and player.h in the precompiled header place PedIntelligence.cpp's `.bss` and the build still matches; protCheck's constants follow no header list

Family: tools

**Symptom:** a file's `.bss` order points at a header that #3573's 20-header precompiled header doesn't hold, and you want
to know whether adding that header fits the rest of the original. There are two leads:
- **datU:** PedIntelligence.cpp's c0afe0-c0b030 (`CDecisionMakerTypes::m_types`, `ScriptReferenceIndex`,
  `m_bIsActive`) only comes out in the original's order if PedIntelligence.h is precompiled, since its inline
  constructor reads the three arrays first.
- **datC/datE:** protCheck.cpp's six header constants sit where only a build without the precompiled header puts them.

**Measured** (crS, 2026-11-21, on eeb8045ec). Each candidate is a copy of `src/Game/precompiled.h` with one header added,
passed as `GTASA_PCH_FILE`, and is measured three ways:
- the unit's object from `try-func.py --keep`, its `.bss` symbols read with `objdump -t`;
- a full `build.py`;
- crO's `cwprobe.py --shifts -16:16 --add 42f3c0`, run with the same variable after the base had been rebuilt to
  `matches`.

On this main, with the plain 20-header list, all of these windows hold 0: Camera -10..0, PedGroup -5..0, Stats -3..+2,
ControllerConfig 0..+2, AEPoliceScanner 0..+11 and carctrl's 430050 -4..+4. carai's 41da30 and carctrl's 42f3c0 match
at every shift from -16 to +16.

| candidate | data that comes out right | build.py | windows at 0 |
|-|-|-|-|
| + PedIntelligence.h | PedIntelligence.cpp, with Android's three definitions after `m_pPedDecisionTypes`: `m_types` +0, `ScriptReferenceIndex` +0x14, `m_bIsActive` +0x3c, `m_pPedDecisionTypes` +0x50, the original's c0afe0/c0aff4/c0b01c/c0b030. Without the header they come after `m_sDeadPedWalkingTimer` | 11 bytes differ: UpdateCarAI 41da30 (4), CCarCtrl 42f3c0 (4), ControllerConfig 52fe10 (3) | 41da30 and 42f3c0 differ at every shift from -16 to +16; 52fe10 differs at 0 and matches at +1..+16; the rest keep 0 |
| + player.h, then PedIntelligence.h | the same | 3 bytes differ, in 52fe10 only. With one more symbol at ControllerConfig.cpp's top and the arrays placed (row grown to c0afe0, asm/bss file gone), it `matches`, `try-func.py --all` has 0 failed, and check-relocation has 0 bytes. data-map has no PedIntelligence.cpp `.bss` left | everything keeps 0 except 52fe10 (+1..+16). AEPoliceScanner 0..+7, Camera -10..0, Stats -1..0, PedGroup -5..0, carai and 42f3c0 -16..+16 |
| + World.h | against: with Android's order, `ms_nCurrentScanCode` goes from the end of the CWorld statics (the original's) to first, and an initialiser-free `FilledColPointIndex` goes first too | 14 bytes differ | AEPoliceScanner 4e6f60 and StencilShadows 710d50 differ at 0 |
| + Pools.h | nothing: the `= NULL` definitions come out in definition order either way, and without them in exact reverse either way | 84 bytes differ | AEPoliceScanner 4e6c30 and 4e6f60 and StencilShadows 710d50 differ at 0, and Camera's room is 0..0 |
| + cover.h | nothing: the same as without it, with or without the two `= 0`s | 129 bytes differ | Camera 51a740 and 51b120, Stats 55a780, and PedGroup 5f8180 (no shift from -16 to +16) differ at 0 |
| + GenericGameStorage.h | not measured | 66 units don't compile: windows.h's `MoveMemory` against MemoryMgr.h | - |
| + Camera.h, handlingMgr.h or both | against: protCheck.cpp keeps 5, 1 or 0 of the six constants, and the original computes all six there (`.CRT$XCU` 8a59d8) | not built | - |
| + font.h, color.h or dma.h; the empty header | protCheck.cpp's constants stay in the `/Yu` order: `MIN_HORIZONTAL_ACCEL`, `HEADER_CONST_1_50`, `HEADER_CONST_100_3_6`, `GAME_ACCELERATION_CONST`, `G_fGravity`, `GAME_VELOCITY_CONST` | not built | - |

What the rows show:
- **PedIntelligence.h:** it adds six headers along with itself: EventGroup.h, EventHandler.h, TaskManager.h,
  TaskTimer.h, TaskTypes.h and WeaponInfo.h. None of them reaches Camera.h, so pchbss's rule on the header constants
  doesn't rule it out.
  - **Stand-ins:** Game.cpp's stand-in `CDecisionMakerTypesFileLoader`, `CEventScanner` and `CInterestingEvents`, and
    TaskThreatResponse.cpp's `CNearbyFireScanner`, are redefinitions with the header precompiled. Without them, the
    real classes give the same bytes.
  - **Count:** a unit that already includes part of the header's closure moves less. Camera.cpp and PedGroup.cpp move
    0 mod 64, AEPoliceScanner and StencilShadows -1, and Stats and ControllerConfig +5.
  - **carai and carctrl:** UpdateCarAI and 42f3c0 (which isn't on the fragile list) follow FindPlayerCoors' number,
    #3573's commute-rank band. The header's symbols go ahead of carai.cpp's and carctrl.cpp's own `player.h`, so that
    number leaves the band. player.h ahead of PedIntelligence.h in the header gives FindPlayerCoors its number inside
    the header, and both match again at every shift.
  - player.h has no data evidence of its own: it is only what the counts need.
- **A `#define` in the precompiled header costs no symbol.** The 20 headers plus one `#define` build to `matches`. So a
  copy of the header can define a macro, and the files it would break can test that macro to drop their stand-ins.
- **protCheck.cpp is a `/Yu` unit.** With Android's 32 `g_protCheck_*` dwords (its protCheck.cpp:8-12) defined, the
  precompiled header gives `trapDisplay`, `triggerDisplay`, `g_protCheck_31`..`_00`, which is the original's
  c8cde8-c8cf68 exactly. `GTASA_PCH=0` scatters the 34 names by bucket, with `triggerDisplay` first. No header list
  gives the six constants' order, and both builds put the constants after the arrays, where the original has them
  before.
- **The six constants come out exactly as the original has them in event.cpp built without the header.** event.cpp is
  the unit between WeaponInfo.cpp and protCheck.cpp, and it includes Camera.h. With handlingMgr.h added, as the
  original's Camera.h brings it to all 285 units, `GTASA_PCH=0` gives `GAME_ACCELERATION_CONST`,
  `MIN_HORIZONTAL_ACCEL`, `HEADER_CONST_1_50`, `HEADER_CONST_100_3_6`, `GAME_VELOCITY_CONST`, `G_fGravity`. That is
  c8cdcc-c8cde4's order, after the file's plain globals. Under the header it gives the `/Yu` order.
  - **That reading fits datE's alignment:** a 4-aligned event.cpp section from c8cdbc holds 16 bytes of its own and
    the six, then comes 4 bytes of padding, then protCheck.cpp's 8-aligned section at c8cde8.
  - **What it changes:** 8a59d8's six `.CRT$XCU` entries would be event.cpp's, and the original's protCheck.cpp
    wouldn't include Camera.h.
  - **What blocks it:** the build has no per-file precompiled-header setting, and the 16 bytes have no reader or name.

**Try:** to test a header for the precompiled header:
1. Copy the header, add the candidate, and set `GTASA_PCH_FILE=<copy>`.
2. Guard the stand-ins it would redefine with a macro the copy defines.
3. Read the unit's `.bss` from `try-func.py --keep` with `objdump -t`, then run a full `build.py`.
4. Rebuild the plain base, so that try-func compares against a matching build, and run cwprobe with the same variable
   and `--add 42f3c0`.

A header that adds many symbols ahead of `player.h` takes FindPlayerCoors out of carai's and carctrl's bands. Putting
player.h in the header ahead of it brings them back.
