# An asm data file whose start address has a config/data row is dead, as build.py never links it

Family: tools

**Symptom:** an `asm/data/` (or `rdata`, `bss`) file is still in the tree and in `config/link.txt` for a range whose
data is already placed from `src/`, so it looks like the same bytes are covered twice, or like a piece still to place.
`asm/data/008d5068_unk_8d5068.asm` (221 lines) was left after PointLights.cpp's and PostEffects.cpp's rows were added
(`8d5068` `?FogSizes@@3PAMA`, `8d5088` `?m_bSeamRemover@CPostEffects@@2_NA`).

**Try:** check its start address against `config/data/`. `build.py`'s `asm_files()` drops every asm file whose start
address is a placed function, a thunk or a `config/data/` row (`read_data()`: "An asm/ file with a row at its start is
replaced by the rows from there to the next file"), so such a file is never assembled: its labels come from
`config/labels/`, and its `link.txt` line is only an anchor for the order. lds6 (#3671) deleted 8d5068's file and kept
its `link.txt` line, and the build still matched. A file whose start has no row is still linked and must stay until a
row starts there. On main after #3671, no asm data file starts at a `config/data/` row (doc14's scan of
`asm/{data,rdata,bss}` against the 9,707 row addresses).
