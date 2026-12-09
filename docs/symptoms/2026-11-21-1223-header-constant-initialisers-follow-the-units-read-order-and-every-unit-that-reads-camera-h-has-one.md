# Header-constant initialisers follow the unit's read order, and every unit that reads Camera.h has one

Family: data

**Symptom:** you want to know which file owns a header-constant initialiser, or whether an include order (Android's,
say) fits the original. Camera.h's `MIN_HORIZONTAL_ACCEL` and handlingMgr.h's five are the only header constants with a
dynamic initialiser, in 285 and 230 files. In the exe the six come first in each file's `.text$yc`, `.rdata` and
`.CRT$XCU`, ahead of its own globals. Of the 229 files with both, 226 have Camera.h's first and 3 have handlingMgr.h's
first (AEPoliceScannerAudioEntity.cpp, AERadioTrackManager.cpp and handlingMgr.cpp).

**What cl 13 does** (crV, black-box test files compiled with the build's flags):
- **Without a precompiled header,** a namespace-scope constant that needs a dynamic initialiser gets one in every unit
  that reads its header, used or not. The `_$E<n>` numbers, the `.text$yc` sections, the `.CRT$XCU` entries and the
  `.rdata` copies of its operands all follow the order the unit READS the definitions, so headers come in read order,
  and file globals between two includes come between their constants. Use doesn't move them: a function that reads the
  second header's constant first changes nothing. `.bss` doesn't follow read order: without the header it's cl's name
  hash.
- **Under `/Yu`,** a constant in the precompiled header is emitted only in a unit that refers to it. Its `_$E` keeps
  the header's number (`_$E1`), but its `.text$yc` section and its `.rdata` operand come after everything of the unit's
  own stream. A const aggregate there (`const RGBA COL = {...}` read by address) behaves the same way: in `.rdata` it
  goes after the unit's own constants and file-scope tables. In `.bss` it sits where the unit first refers to it. The
  `/Yc` object gets its own copy, which build.py throws away.
- **What that rules out:** the exe has these constants in files that never read them, always ahead of the file's own
  initialisers. So Camera.h and handlingMgr.h weren't in the original's precompiled header, or in any header that
  includes them. That fits #3573's list. Each file's constants also show which of the two headers it reaches first.

**What the exe shows, unit by unit** (crV's table: the exe's `_$E[...]` rows against our compiled objects and a
textual include walk, which agrees with every object):
- **Ours matches the exe in every unit but two.** Neither had a slot of its own in the exe:
  - AnimBlendAssocGroup.cpp reads Camera.h through Android's ModelInfo.h and BaseModelInfo.h. It needs CBaseModelInfo
    complete for `CreateInstance`, and BaseModelInfo.h's `GetLodDistance` needs CCamera.
  - event.cpp reads Camera.h for `TheCamera.Cams[...]`.
  - In both, our extra initialiser was simply dropped.
- **84bed0 is AnimBlendAssocGroup.cpp's.** It fits that file exactly: the object's whole `.rdata` and `.bss` are the
  0.005 at 85c6c8 and `MIN_HORIZONTAL_ACCEL` at b4ea04. So AnimBlendAssociation.cpp reads no Camera.h, as in Android's,
  and its `.bss` is Android's plain `bool gbInAnimCallback;` alone at b4ea08, with no selectany.
- **855e40-855ee0 are event.cpp's.** protCheck.cpp reads neither header, as in Android's. This fits crS's
  `.bss` reading (the six in the no-PCH order at c8cdcc, event.cpp's) and datE's alignment.
- **Android's include orders don't fit the exe in 46 units** when read against our headers, and in 36 against
  Android's own. In each, handlingMgr.h comes before Camera.h:
  - the path is AudioEngine.h, AERadioTrackManager.h or Vehicle.h, then AEVehicleAudioEntity.h, then handlingMgr.h;
  - it's ahead of the first Camera.h in Android's (often alphabetical) list;
  - Stats.cpp's 31 bytes in pay10 (#3698) were this.
  - 34 of our 46 already put Camera.h first with a comment that names the initialisers. The other 12 do it with no
    comment: AEPedSpeechAudioEntity, AEScriptAudioEntity, script4, script5, script9, script13, stuntjump, MenuSystem,
    specialfx, savegame_overlay, Automobile and cargen. datK (#3707) has since added the comment to those 12, with
    the address of each file's `MIN_HORIZONTAL_ACCEL` initialiser (script5.cpp:15, 84ad20), same bytes.
  - If the original's AEVehicleAudioEntity.h had read Camera.h before handlingMgr.h, 44 of the 46 would fit. The two
    left over, AEPoliceScannerAudioEntity.cpp and AERadioTrackManager.cpp, read handlingMgr.h first in the exe. So
    neither header list is the original's.
- **What the exe can and can't settle.** For an include order, it says only whether Camera.h or handlingMgr.h was
  reached first, and whether the file read either. It can't place any other header, because no other header defines
  a dynamically initialised constant. Android's include lists are its own reconstructions: where they contradict the
  exe, the exe wins.

**Try:**
- Before you change a unit's include order, check that Camera.h is still reached before handlingMgr.h exactly where
  the exe says so. `try-func` on the unit isn't enough. Its `_$E[...]` keys place the code by name, so only a full build
  catches the moved `.rdata`/`.bss` operands.
  The count windows don't catch it either. In pay10 (#3698), Stats.cpp in Android's include order (Android
  Stats.cpp:18-48) kept its window at 0..0 in crU's `cwprobe --full`, but the full build differed by 31 bytes in the
  initialisers at 84e620-. Stats.cpp:1-2 records this. Android's orders for train.cpp (with Camera.h kept first),
  Camera.cpp and ControllerConfig.cpp landed in the same PR, with the full build matching.
- If a unit has a Camera.h or handlingMgr.h initialiser the exe lacks, its block belongs to the neighbour whose
  `.rdata`/`.bss` it fits. Move the rows (matched, data, labels, aliases), not the include. AnimBlendAssocGroup.cpp's
  84bed0 and event.cpp's 855e40-855ee0 were moved this way.
- Tools and the full table: `~/.cache/gtasa-pc/research/crV/` (`incres.py`, `table.py`, `fullseq.py`).
