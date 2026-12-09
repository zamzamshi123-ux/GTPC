# 2026-12-02: #4397 #4373 (tagA) a precompiled header for handy.cpp and Timer.cpp retires two FAKEMATCH tags

**Done:** `frm`'s `.pch`-list lead (#4397 7267516939, #4373 7267517185), landed under the user's 2026-12-01 decision
that lets zsrv's agents open measured `.pch`-list changes. Both tagged forms give way to the text libGTASA has, with
the same bytes, `.bss` and LINK 7 image:

| tag | was | now |
|-|-|-|
| #4397 | GETANIMHIERARCHYFROMATOMIC's body in handy.cpp, after cbsCalcMeanBSphereCenterCB | its body in handy.h, at libGTASA's place (handy.h:125) |
| #4373 | UpdateVariables' clamp written out as an if/else into a local | `SetTimeStep(CMaths::Min(ms_fTimeStepNonClipped, 3.0f));`, the DWARF's two inlined calls on line 394 |

- `src/Game/precompiled_handy.h` holds precompiled.h's headers up to TxdStore.h without matrix.h, which is the only one
  of them that brings Vector.h, and then handy.h. The headers are Timer.h, Clock.h, FileMgr.h, Draw.h, color.h,
  Quaternion.h, TxdStore.h and handy.h.
- handy.cpp moves to it from NO_PCH_UNITS, and Timer.cpp moves to it from precompiled.h.
- The wiring is the same "made and used as EMPTY_PCH_HEADER is" as #4610 and #4738. In tools/build.py that's
  `HANDY_PCH_HEADER`/`HANDY_PCH_UNITS` and `second_pch_header`. In tools/gen-ide.py it's
  `HANDY_PCH_THROUGH`/`HANDY_PCH_UNIT` (`gtasa_handy.pch`). ide/ is regenerated.

## Learned

- **handy.obj (frm's rule H1):** with Vector.h anywhere in handy's `.pch`, cbsCalcMeanBSphereCenterCB waits on CVector's
  `+=`, `+` and MagnitudeSqr. Without Vector.h, handy.h's records come ahead of the unit's first function unless about
  Quaternion.h's worth of other IL comes first.
  - Along precompiled.h's prefix without matrix.h, handy.h after color.h gives 1 out of order. After Quaternion.h,
    TxdStore.h or tag.h it gives 0, and after Streaming.h it gives 1.
  - Under this header GETANIMHIERARCHYFROMATOMIC's record falls between cbsCalcMeanBSphereCenterCB's and
    GetSkinHierarchy's, where the original's copy is (734a10).
- **Timer.obj (frm's rule T1):** under a prefix of precompiled.h's list from matrix.h on, CMaths::Min's record is past
  UpdateVariables', so it waits to the end of the unit. Under Timer.h through Draw.h, or this header, it's in place
  (5618d0).
  - Timer.h has to stay precompiled: the maths, placeable and empty headers change Timer.obj's `.bss`.
  - Timer.obj gets a COMDAT of `?Min@CMaths@@SAMMM@Z`. LINK takes IplStore.obj's (404330), which is linked first, so
    the image doesn't change.
- **The control:** the same source with the old lists (handy.cpp without a `.pch`, Timer.cpp on precompiled.h) gives
  copies 7 to 8 (handy) and own functions out of place 0 to 1 (Timer's UpdateVariables). The new header is what places
  both.
- **handy.h's readers:** the body adds one symbol to every unit that reads handy.h. It renumbers their `$L`/`$T` labels
  (objcmp: 53 objects, `.text$x`/`.xdata$x` names only) and moves Camera.cpp's and Init_overlay.cpp's count windows by
  +1:
  - Camera: -0..+12 becomes -1..+11, the same width.
  - Init_overlay: -31..+30 becomes -31..+29 on main 1b54afb45, and -30..+32 became -31..+31 on 86f655aaa. -31 is
    cwprobe's limit, so its downward room goes past what it measures.

  Nothing narrows below config/count-windows.csv. 51a740 now reaches -1, one wider than the file's -0, and the file is
  left as it is.

## Measured

On main 1b54afb45 (after #4802), against this change merged with it. The same numbers held on 86f655aaa before #4802:

| | main | this |
|-|-|-|
| build | `matches` 23343eaae1b8ec10, normal e995938f1bcf7766 | the same (twice) |
| copies out of order (seq2) | 7 in 3 objects | 7 in 3 objects |
| own functions out of place | 0 | 0 |
| adjacent original pairs (pairreg) | | fixed 0, regressed 0 |
| LINK 7 image (`--link-only --link7`) | 206 bytes differ | 206, byte-identical to main's image |
| LINK 7 map | | identical but for the timestamp |
| `.bss` (bssdump) | | 0 of 1,036 objects differ |

Gates on this tree:
- try-func `--all`: 0 failed. `build.py --nonmatching`: built.
- check-relocation: 0 bytes differ with no pointer to explain them. data-coverage: 0x0 of 0xc3.
- strict: 20,215 byte-exact, 0 SUSPECT.
- newsyms: 12,875 non-`.text` symbols, none moved.
- objcmp:
  - handy.obj's 61 functions, Timer.obj's 17 and 2dEffect.obj's 42 have the same code and relocations. 2dEffect.cpp's
    own header (#4802) is precompiled.h's plus handy.h, so it holds the body now too, and its order is unchanged.
  - Timer.obj gains the Min COMDAT.
  - handy.obj's unlinked header copies (sqrtf, CMaths::Sqr, GETSKINFROMATOMIC, GETATOMICFROMCLUMP,
    GETANIMHIERARCHYFROMSKINCLUMP) change places among themselves. LINK takes earlier objects' copies of these.
  - Every other difference is `$L`/`$T` numbering.
- `cwprobe --full`: every room but Camera's and Init_overlay's (above) is the same as main's.
- `count-windows.py --shifts -2:2 --check config/count-windows.csv` passes.
- `gen-ide.py --check` and `check-build-tools.py`: exit 0.
