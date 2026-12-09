# 2026-11-27: #3751 (pch7) Main's 53d480 stub as CDraw::InitialiseFog, with GenericGameStorage.h's storage-failed bodies for its room

**Asked (maintainer, 2026-11-27, after #4276):**
- Take Main.obj's EmptyMainFunction1 (53d480) as `CDraw::InitialiseFog() {}`, at Draw.h:57 as libGTASA's DWARF has it.
- Give it the smallest plausible call, tagged FAKEMATCH under a new cleanup issue.
- Find the room GenericGameStorage.cpp's DoGameSpecificStuffAfterSucessLoad needs, with a backed change and no pads.
- Keep own functions at 18, the count windows and `.bss` as they are.

**Answer:** done, with the same bytes. On main 881c28d71 (#4276 merged):
- copies out of order **585 → 568**: Main 19 → 1, and AESoundManager 17 → 18;
- own functions out of place 18 = 18;
- LINK 7 image 287,292 → 287,239 bytes differ (compact) and 283,601 → 283,548 (patched);
- `.bss` the same in all 473 objects;
- every count-fragile window as before, apart from ControllerConfig's, which has more room (below).

## Done

- **Draw.h:** `static void InitialiseFog() {}` after GetAspectRatio. The DWARF declares it at :57, and nothing in libGTASA
  has code for it.
- **Main.cpp:**
  - EmptyMainFunction1 goes, and 53d480's row is renamed `?InitialiseFog@CDraw@@SAXXZ`.
  - The call is `CDraw::InitialiseFog();` in InitialiseGame, ahead of `CGame::Initialise`, tagged FAKEMATCH #4278.
  - The cleanup issue says what's proven and what isn't. The stub is a precompiled copy: as the free stub, it held Main's
    16 later copies out of place. Its name and the call's place aren't proven.
- **The room:**
  - The inline's IL (+0x4f) puts matrix.h's precompiled GetTranslate at 0x4ce8.
  - GenericGameStorage.cpp's Placeable.h GetPosition was at ex 0x4cbd, so it and DoGameSpecificStuffAfterSucessLoad
    were held.
  - GenericGameStorage.h is the first header that unit parses. libGTASA's DWARF has two multi-line in-class bodies there
    that nothing has code for, on PC's `ms_bFailed`: SetStorageFailed(bool) at :211-214 and GetStorageFailed() at
    :215-219. With them in the class after GetSlotSaveDatePC (:204), as the DWARF has them, nothing is held.
  - No count-fragile unit reads GenericGameStorage.h (`count-windows.py --reads`). Its readers are Game, Main,
    GenericGameStorage and its overlap, Frontend, PCSave and savegame_overlay.
- **The count:** AESoundManager.h (precompiled) leaves out `CAESound::SetHeadroom(float)`.
  - libGTASA's DWARF and Android declare it, but PC has no function for it and nothing calls it. That's the class of
    #4276's SetNext/SetPrev payment.
  - It is 2 symbols, against InitialiseFog's.
  - Windows after the change (shifts -8..+8): Camera 51a740 -8..+0, Stats 55a780 -8..+0, PedGroup 5f8180 -4..+1,
    train 6f8170 -2..+8, AEPoliceScanner 4e6f60 -4..+8, carctrl 430050 -8..+6, and the rest -8..+8. Those are all
    the same as before.
  - ControllerConfig.cpp's 52fe10 is the one that moved, and I didn't trace why. Its map was
    `###########....##` (-8..+2) and is now `#.#############..` (-6..+6), so it has more room on both sides.

Gates (on 881c28d71 + this): build.py `matches` (original 23343eaae1b8ec10, patched as config), `try-func.py --all`
0 failed, `--nonmatching --link-only` built, check-relocation 0 bytes with no pointer, `link7.py --nonmatching --check`
0, `gen-ide.py --check` 0, `check-build-tools.py` 0 problems.

## Next

- #4278: a use with evidence for InitialiseFog, or a ruling that the copy is enough.
- Main.obj's last copy out of order and AESoundManager's extra one are precompiled copies at bounds offsets: they're
  the units' IL kind (docs/symptoms/2026-11-27-1736-*).
