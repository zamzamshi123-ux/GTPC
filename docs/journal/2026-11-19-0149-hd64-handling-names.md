# 2026-11-19: hd64, handlingMgr.cpp's `.data` from source (#2746)

**Done:**
- **handlingMgr.cpp** defines Android's `HandlingFilename` (`"HANDLING.CFG"`) and `VehicleNames`, its 210 names the
  original's too: the file's `.data` (8d3970-8d44f4, 0xb84 bytes, the names 8-aligned at 8d3978). The string is
  Init_overlay.cpp's COMDAT, placed already, and the link sends the pointer there with no alias row.
- `data-rows.py data` placed it.

`asm/data`: 0x43e1 bytes in 91 files to 0x385d in 91 (data-coverage.py, on 3393ad84e). `asm/rdata` unchanged.

**Left:** the 4 zero bytes after the names (8d44f4, `carNamesEnd`, a label the code uses as the end of the names)
stay asm: they're the section's alignment to the next file's.
