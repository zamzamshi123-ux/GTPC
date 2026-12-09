# 2026-11-19: fm10, #2977's getters under the naming and membership lines; Frontend_PC.cpp's ComboColour from the asm

**Done:** part of a pass over the last FAKEMATCH group (the small folders' issues and the ones spanning several
folders). Comments only; the exes' bytes don't change.

- **#2977** (PC-only getters as members with invented names) closes. Its sites are 4d83b0 (`GetScanResult`), 4d7880
  (`GetEAXState`), 4d8380/4d8390 (CAETrackLoader's `IsStreamingFromDVD`/`GetDVDDriveLetter`), 4e7f60/4e7f70
  (`GetNumTracks`/`HasTracks`), 52d1b0 (`IsField5cSet`) and 5098e0 (`CPed::HasWeaponLockOnTarget`). What the issue left
  unproven was the names and the classes. CONTRIBUTING.md now settles both: membership needs no tag (#3296 item 1), and
  a name that fits, marked "real name unknown (was sub_...)", is the naming rule (#3299), which each site already
  follows. The bodies are the copies' bytes. objdump finds no direct call to any copy in .text (the callers inline them), so the
  copies show the accessor was there in each unit. The tags become plain notes.
  - `HasWeaponLockOnTarget`'s body sits at the end of Camera.cpp, not in Ped.h. That's the kind #3045 tracks (an inline
    body outside its class's own files), so its tag there now says #3045. The old note said Process_Rocket calls the copy.
    It doesn't: 511b86 inlines the test.
- **#2387, Frontend_PC.cpp's ComboColour** (CMenuManager::DrawContollerScreenExtraText, the button-combo text) is now a
  plain note. The block is PC only: mobile compiles it out, so the DWARF can't list its locals, and nothing contradicts
  the local. The asm shows a named colour, not a temporary: the colour is copied out of its stack slot after the
  constructor, where the function's two `SetColor(CRGBA(...))` temporaries read theirs through the constructor's eax
  (58 bytes off as a temporary). #2387 stays open for its other sites.

**Measured, not fixed:**
- **#2625.** Written in place as `!(... m_nFlags & WEAPONINFO_AIMWITHARM ? true : false)`, which a one-column macro
  would expand to, CanIKReachThisTarget (609f80) is 4 bytes off: the same as `!(bool)(...)`. Only the inline call's
  boundary gives PC's registers, so a macro can't stand in for `IsWeaponFlagSet`.
- **#2238.** One type test with libGTASA's single `GetFrameFromId`, plus a fifth pParentFrame reference that clang
  would drop with its rows (lines 832-834 have none): a dead `pParentFrame = NULL;` in the arm, a second initialising
  store, a self-assignment in an else, or the frame through a block local. Each is 9 bytes off at +1c, as before.
  Android's test order with the dead store is 14.
- **#1233.** libGTASA's pPersonalityResponse has a location (r10, 37d65c-37d6e6 and 37d80a-37d824), but r10 is the
  constant 0 set at 37d658, so it says nothing about the dropped block's content.
