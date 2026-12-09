# 2026-11-19: hd69, the `.bss` of three files whose headers' inlines touched their statics first (#2746)

**Done:** three files' `.bss` in the original's order. Two of them needed a header inline's body out of the header,
tagged FAKEMATCH (#3382).
- **ColStore.cpp** (965554-965594):
  - `IsValidSlot`'s body moved to ColStore.cpp, after its statics.
  - `GetFirstModel`'s and `GetLastModel`'s bodies moved to FileLoader.cpp.
  - `m_onlyBB` defined ahead of `ms_pColPool`: the original has it after the pointer, at 965564.
- **World.cpp** (b7cba8-b9acd0):
  - `CWorld::PlayerInFocus` defined in Android's place. No file defined it before.
  - `FilledColPointIndex` defined ahead of `#include "World.h"`, as World.h's inlines touch `ms_nCurrentScanCode`
    first and the original has `FilledColPointIndex` after it.
- **GenericGameStorage.cpp** (c15f60-c16f18): every `CGenericGameStorage` static is defined, where only the header
  declared them, plus Android's `SlotSaveDate` and a placeholder for the 4 bytes at c16ee4 that nothing reads.
  - Moved out of GenericGameStorage.h (libGTASA's DWARF has them there):
    - `GetSlot`'s body to Frontend.cpp and PCSave.cpp;
    - `GetSlotPC`'s and `GetSlotFileNamePC`'s to PCSave.cpp;
    - `GetSlotSaveDatePC`'s to GenericGameStorage.cpp.
  - **PC's declarations:**
    - `ms_LoadFileNameWithPath` and `ms_LoadFileName` are `char[100]` at c15f60 and c15fc8. Each is 8-aligned and they
      are 0x68 apart, so 97 to 104 bytes; Android's are 260.
    - `ms_SaveFileNameJustSaved[260]` is at c16030.
    - The two 560-byte arrays are `ms_SlotSaveDate[8][70]` (c16138) and `SlotSaveDate[8][70]` (c16b88, read by nothing:
      PopulateSlotInfo's pointer there is the end of `ms_SlotFileName`).
    - `ms_ValidSaveName` is 260 bytes (c16db8). The menus' reads at c16eb8 are `ms_Slots[i - 1]`.
  - The section is these definitions reversed, which isn't Android's order.

**Learned:**
- **AnimManager.cpp could be done the same way, but it isn't, because the count-fragile functions block it.** It would
  take `GetNumAnimAssocDefinitions`' body out of AnimManager.h, into its four callers, with `ms_aAnimAssocGroups`
  defined first and the two `animationStyleCount` externs read as the member. Its section then comes out as the
  original's, b4ea28-b5eb2c.
  - On e78cd338d every count-fragile function still matched with it.
  - Since #3388 (hd70's ped header inlines), it breaks Camera.cpp's 51a740 and PedGroup.cpp's 5f8180. AnimManager.h is
    in Ped.h and Vehicle.h, and the build then differs by 13 bytes there.
  - try-func.py doesn't see it: it gives 0 failed on both files. Only build.py's link does.
- ColStore.h and GenericGameStorage.h are in neither of those two files, and every count-fragile function matches.
- streaming.cpp and Clock.cpp are left as they were too:
  - Streaming.h's `HasModelLoaded` has 28 callers in other files;
  - Clock.h's `GetGameClockHours` has 16 and the other getters 1 to 6, 33 files in all.

  Moving those bodies into each caller isn't a sensible fix. The way to undo this would be what the original did,
  per docs/decompiling.md: building with the headers in the precompiled header (#3382).

**Gates:** see the pull request.
