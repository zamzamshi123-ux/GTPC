# 2026-11-30: C3dMarker's constructor and destructor implicit, as libGTASA's DWARF has them (#4475)

**Done:** specialfx.obj's two copies out of order (C3dMarker's constructor and destructor at 720f60/720f70, 2 of #4475's
92) are in place. specialfx.h no longer declares `C3dMarker() {}` and `~C3dMarker() {}`. To keep every count-fragile
function's symbol numbers, it now declares two static members that libGTASA's specialfx.h has and ours didn't:
`C3dMarkers::m_colDiamondMat` and `CMirrors::reflBuffer`. Measured on main a704c476b:

| | main | this |
|-|-|-|
| build | `matches` | `matches` (normal exe too), twice |
| copies out of order (cen6 on the LINK 7 maps) | 92 in 27 objects | **90** in 26 |
| own functions out of place | 0 | 0 |
| LINK 7 image (`--link-only --link7`) | 6,337 bytes differ | **6,261** |
| `.text` bytes in place | 0x42a292 | 0x42a2ce |
| strict, byte-exact of 20,759 | 19,731 | 19,742, 0 SUSPECT |
| `.bss` (bssdump) | | 0 of 1,036 objects differ |

try-func --all gives 0 failed, `--nonmatching` builds, data coverage is 0x0 of 0xc3, and
`count-windows.py --shifts -2:2 --check config/count-windows.csv` passes, with every window as main's.

**Learned:**
- libGTASA's arm64 DWARF gives C3dMarker's constructor and destructor DIEs `DW_AT_artificial` and no decl_line. So
  they're implicit, not declared in the class.
- As implicit members, cl 13 writes them where their first user is parsed (imp2's G1, hold2's G0). That's
  m_aMarkerArray's definition in specialfx.cpp, after CShinyText's and ahead of CCheckpoint's, which is the original's
  run (720f50, 720f60, 720f70, 720f80).
- As in-class bodies they were `.pch` records. They came out at their key, ahead of CBulletTrace's.
- The two bodies were 4 `.pch` symbols. Without them, every main `.pch` unit's key symbols move by -4 (il-dump: Camera's
  Process_DW_HeliChaseCam 13668 → 13664). That breaks 51a740, 52fe10 and 55a780.
- libGTASA's specialfx.h declares four members ours lacked:
  - `C3dMarkers::m_colDiamondMat` (:318), 2 symbols;
  - `CMirrors::reflBuffer` (:509), 2 symbols;
  - `CMirrors::RenderReflections` (:533) and `RenderReflBuffer(bool)` (:543), 3 symbols between them.
- The two data members make up exactly the 4, so every key is back at main's number. All four would be +3, which
  breaks 4e6f60 and 5f8180.
- Removing the pair also moves later `.pch` records' keys. That reorders unselected `.pch` copies in 22 other objects
  (objcmp), but their LINK 7 rows don't change: the census moves only in specialfx.obj, and pairreg reports no pair
  reversed.

**Decided:** both declarations are the DWARF's text at its places. No PC function reads either, so they cost no data
and no code. The header says what they pay for.

**Next:** the other 90 copies are in #4475's census (cen11).
