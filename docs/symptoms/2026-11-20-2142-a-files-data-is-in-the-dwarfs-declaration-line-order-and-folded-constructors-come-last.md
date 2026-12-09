# A file's `.data` is in the DWARF's declaration-line order, and folded constructors come last

Family: data

**Symptom:** a file's own `.data` section has the right values but in another order than the original's, and the
file's functions are in the exe's order, not Android's, so "next to its function" gives no order at all. Camera.cpp's
`.data` (8cc380-8ccc78): `CARCAM_SET` ahead of `PEDCAM_SET`, `DEADCAM_*` ahead of `ARRESTCAM_*`, `vecHeadCamOffset`
ahead of `vecPedPosEst`.

**Try:** sort the file's initialised globals by libGTASA's DWARF `DW_AT_decl_line` (`llvm-dwarfdump
--debug-info=<the CU's offset> -c`, the CU found with `--regex --name '.*Core.Camera\.cpp$'`): PC's `.data` is that
order exactly, with PC's own additions (three unknown floats, `nCarCamStartMode`) in between. cl 13 lays the
section out in definition order, plain initialised ones first. A class object whose inline constructor is folded
(`static CVector v(0.0f, 0.0f, 10000.0f);`, no `.CRT$XCU` entry) comes after all of them, in its own definition
order, wherever it's defined: Camera.cpp's five CVectors are 8ccc3c-8ccc78, after the plain ones however they're
interleaved. Each folded one still takes a pair of `$E`/`$S` numbers, so defining one more ahead of a function
renames that function's guard (`$S40` of Process_1rstPersonPedOnPC became `$S60` with LookatOffset,
vecPedPosTrend and the wheel camera's two ahead of it): rename config/data's and config/aliases' rows from
`il-dump.py --grep '\?\$S'`. A definition that has to come after its first use keeps an `extern` there (no symbol
cost); a file static can't, so it pulls everything ahead of it in the order up before its own first use
(`gDuckBugFixLo`, read by ResetDuckingSystem, puts the whole run from `fTestShiftHeliCamTarget` on ahead of it).

**Not reversed like `.bss` (datC, #3645):** under the precompiled header a file's plain `.bss` globals come out in the
reverse of their definitions
([decompiling.md](../decompiling.md#the-original-was-built-with-a-precompiled-header)), but its `.data` is in
definition order, so when the original's `.data` has two tables the other way round from Android's text, the
definitions are swapped, not left for the layout to turn. text.cpp's case tables at 8d3038 and 8d30b8:

```cpp
// The original's .data has UpperCaseTable first (8d3038) and FrenchUpperCaseTable after it (8d30b8): Android defines
// them the other way round
static unsigned char UpperCaseTable[128] = {
...
static unsigned char FrenchUpperCaseTable[128] = {
```
