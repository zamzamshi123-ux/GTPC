# 2026-12-01: #4475 (ee) entryexits.cpp on a precompiled header of its own, and the .bss rule that lets it

**Done:** six of entryexits.obj's seven copies out of order are now in place, with the same bytes and `.bss`.
It lands under the user's 2026-12-01 decision that lets zsrv's agents open measured `.pch`-list changes.

- `src/Game/precompiled_entryexits.h` holds precompiled.h's headers without entryexits.h, ColStore.h and
  loadingscreen.h (both of those bring Rect.h), and with Vector2D.h ahead of matrix.h. entryexits.cpp is its only unit.
- entryexits.cpp's static definitions are in libGTASA's order. Five of them are initialised: mp_QuadTree, mp_Active,
  mp_poolEntryExits, ms_numVisibleEntities and gpEntryExitCycle. gpEntryExitCycle moves to libGTASA's :780, ahead of
  GotoNextEntryExit.
- It's wired as #4753's header is:
  - in tools/build.py, `ENTRYEXITS_PCH_HEADER`/`ENTRYEXITS_PCH_UNITS` and `second_pch_header`;
  - in tools/gen-ide.py, `ENTRYEXITS_PCH_THROUGH`/`ENTRYEXITS_PCH_UNIT` (`gtasa_entryexits.pch`);
  - ide/ is regenerated.

## Learned

- **The contradiction (`rw1`).** The original's run starts with Rect.h's and entryexits.h's copies:
  - CRect(CVector2D, float) 43e020, CRect::GetCentre, CEntryExit::SetFlag and GetCentre;
  - then CPlaceable::SetHeading 43e0c0;
  - then Vector2D.h's three, 43e0e0-43e110.

  Within one `.pch`, Rect.h's records always follow Vector2D.h's, so the unit must parse Rect.h and entryexits.h
  itself. But then CEntryExitManager's in-class accessors read four statics in the unit's own IL, which moved them to the
  end of the `.bss` block (rule BSS-Y). The original's block looked like plain reverse definition order.
- **Rule BSS-Z** (real cl 13 `/Yc`+`/Yu` black boxes, `struct M { static int a..f; }`). Under `/Yu` a unit's `.bss` is
  three lists, in this order:
  1. the uninitialised statics, in reverse order of creation. A static is created by its first use in the unit's own IL
     (a read or write in a unit-parsed inline, called or not) or else by its definition. This is BSS-Y.
  2. the statics defined with a zero initialiser (`= 0`, `= NULL`), in definition order. Reads before them don't count.
  3. the dynamically initialised ones (header constants), in definition order.

  | box | text | `.bss` |
  |-|-|-|
  | a0 | no reads | f e d c b a |
  | a1 | in-class GetB, GetE read b, e | f d c a e b |
  | a3 | a1 with every definition `= 0` | a b c d e f |
  | b5 | a1 with only b and e `= 0` | f d c a b e |
  | b7 | no reads, a and f `= 0` | e d c b a f |
  | c2 | a1 with b, c `= 0`, plus two dynamic consts | f d a e b c K1 K2 |

  None of these change anything:
  - whether the accessors are called;
  - whether the statics are declared before or after them;
  - `volatile`, `private`, or a write instead of a read;
  - an out-of-class `inline` body in the header.

  Only a body that comes after the definition, in the .cpp, doesn't count.
- **The fit.** The original's block is: ms_entryExitStack, ms_bBurglaryHousesEnabled, ms_oldAreaCode,
  ms_visibleEntityList, ms_bWarping, ms_pDoor, ms_spawnPoint, ms_entryExitStackPosn, ms_bDisabled, ms_exitEnterState,
  then mp_QuadTree, mp_Active, mp_poolEntryExits, ms_numVisibleEntities, gpEntryExitCycle.
  - The first ten are list 1 reversed. That's the three statics the accessors use, in the class's order (GetEnterState,
    DisableAllEntryExits, ClearEntryExitStack), then the other seven in libGTASA's definition order.
  - The last five are list 2, also in libGTASA's order, with gpEntryExitCycle last, as at :780.
  - That set of five is the only one that works. List 2 has to be a suffix of the block that rises in libGTASA's order.
    Any shorter suffix leaves mp_QuadTree in list 1, between ms_bWarping and ms_visibleEntityList.
- **DWARF (libGTASA armv7).** GetEnterState :139, GetEntryExit :140, DisableAllEntryExits :145,
  ClearEntryExitStack :156 and GetEntryExitPool :161 are in-class one-line bodies (definition DIEs with no decl_line,
  inlined in other CUs). So the reads are real, and out-of-line accessors aren't backed. The static definitions carry
  no decl_line. Their order comes from libGTASA's `.bss` (clang lays them out in definition order) and Android's text.
- **SetHeading left.** Vector2D.h in any of the four slots ahead of matrix.h leaves CPlaceable::SetHeading out.
  `rw1`'s sweep of later slots sends WarpGangWithPlayer (own) or Camera.h's copies out instead.
- Under precompiled.h, the new definitions alone would break the `.bss`: with the class precompiled nothing is read,
  so it's plain definition order. The two parts go together.

## Measured

The baseline is main e9925c8bb. This change was measured on top of it, in the same worktree, with serial runs.

| | main | this |
|-|-|-|
| build | `matches` 23343eaae1b8ec10, normal exe matches | the same (twice) |
| copies out of order (seq2) | 21 in 8 objects | **15** in 8 objects (entryexits 7 -> 1) |
| own functions out of place | 0 | 0 |
| adjacent original pairs (pairreg) | | fixed 1, regressed 1 (SetHeading -> CVector2D()) |
| LINK 7 image (`--link-only --link7`) | 957 bytes differ | **716** (-241) |
| LINK 7 `.text` in place | 0x42acd5 | 0x42ad97; other sections 100% |
| strict | 20,160 byte-exact, 0 SUSPECT | 20,170, 0 SUSPECT |

Gates on this tree:
- try-func `--all`: 0 failed. `build.py --nonmatching`: built.
- check-relocation: 0 bytes differ with no pointer to explain them. data-coverage: 0x0 of 0xc3.
- newsyms: 12,875 non-`.text` symbols, none moved.
- fncmp (cl's numbered labels normalised): entryexits.obj's 161 functions have the same bytes and relocations, and
  its other sections are the same. objcmp's other differences are only RenderWare timestamp/debug bytes.
- bssdump: entryexits.obj's `.bss` has the same symbols, offsets and size (220).
  - The one line that differs is the section's index (4 -> 3). cl now makes `.bss` ahead of the 12-byte `.rdata`,
    because the unit's own IL touches a static first. The linked image doesn't see the index.
  - The other 1,035 objects are the same.
- cwprobe `--full`: all -9..+14, and every joint room is the same as main's. The unit hosts no count-fragile function.
- `count-windows.py --shifts -2:2 --check config/count-windows.csv` passes, and the csv is unchanged.
- `gen-ide.py --check`: exit 0.
