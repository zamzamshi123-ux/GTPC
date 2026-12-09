# 2026-11-19: hd68, clouds.cpp's `.data` from source, and two 4-byte pads (#2746)

**Done:**
- **clouds.cpp**: the file's `.data` is in the DWARF's line order, as the original's is (8d5370-8d579c): `BowRed`,
  `BowGreen`, `BowBlue` (86-88), the three `m_fVolumetricCloud*` values, `LowCloudsX`/`Y`/`Z` (113-115), the stars
  (160-162), `RandomArray` (1056), `fgMovingFogAlphaFader` (2602). They're all defined at the top now. Between
  `LowCloudsZ` and `StarCoorsX` the original has 113 floats nothing on PC reads and no source names (8d5428-8d55ec,
  after a 4-byte pad, as cl 8-aligns an array that large). They're `aUnusedCloudValues[113]`, with a `// real name
  unknown` comment; whether they were one array or several doesn't change the bytes. It isn't `static`, as cl could drop an unreferenced
  static. These are hd64's "0x1f8 and 0x140 runs at 8d53f4 and 8d5658" (LowCloudsZ and the unknown floats, and
  RandomArray).
- **The pads after door.cpp's and handlingMgr.cpp's `.data`** (8d396c and 8d44f4, 4 zero bytes each) are their
  rows' fill now (28 to 32 and 2948 to 2952 bytes), and their asm files are gone. 8d44f4 is IDA's `carNamesEnd`:
  GetHandlingId's loop end, `VehicleNames + 0xb7c` in the compiled code, so nothing needs the label. A
  config/labels row keeps the name at the end of `VehicleNames`, which is how the original's source most likely had it
  (the array's end, not a variable).
- `data-rows.py data` placed clouds.cpp's section and osw.cpp's `.CRT$XCU` entries (8a59f0, 0x20), which it found
  ready.

`asm/data`: 0x2d1d bytes in 87 files to 0x28c9 in 83 (data-coverage.py, on 88a12e47a). `asm/rdata` unchanged (0x1e96 in 99).
