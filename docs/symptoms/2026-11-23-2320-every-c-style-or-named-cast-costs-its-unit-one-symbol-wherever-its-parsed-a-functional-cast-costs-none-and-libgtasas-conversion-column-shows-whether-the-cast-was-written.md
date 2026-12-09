# Every C-style or named cast costs its unit one symbol wherever it's parsed, a functional cast costs none, and libGTASA's conversion column shows whether the cast was written

Family: tools

**Symptom:** a backed form needs a cast our text lacks, or our text has a cast libGTASA's columns don't fit, in a
count-fragile unit ([count-fragile functions](../decompiling.md#count-fragile-functions)) with no room for one more
symbol. rol3 (#3970) measured one such cast, ImproveNearClip's `(float)nd` in Camera.cpp, at one site: it cost the unit
one symbol, and Process_DW_HeliChaseCam (51a740) moved
([11-23-1635](2026-11-23-1635-same-typed-locals-androids-drafting-swapped-show-only-in-their-location-lists-so-vote-by-the-def-and-use-rows-lines-and-by-column-only-at-an-arithmetic-operator.md)).
The statement table in
[11-22-1158](2026-11-22-1158-what-each-declaration-costs-in-symbol-numbers-measured-so-cwpredict-counts-classes-enumerators-and-redeclarations-right.md)
says "cast 1", but not which casts, or where.

**Try:** price each cast by its form, and pay a backed cast with an unbacked one in the same stretch of the unit. cpy
(#3979) measured the forms with crX's `calib.py` and il-dump, cold and warm, with the same numbers both ways (specs
`~/.cache/gtasa-pc/fm/cpy/spec/c1.txt` and `c2.txt`):

| Cast | Symbols |
|-|-|
| C-style `(T)x`, any `T`: int and float, a typedef (`int32`, `Int32`), a no-op `(int)` of an int, a narrowing `(uint8)`, an enum either way, a pointer up, down or to `void *`, `(const T *)`, `(void)x` | +1 each time it's written. Two casts are +2, the same cast twice +2, and a nested `(float)(int)f` +2 |
| `static_cast`, `reinterpret_cast`, `const_cast` | +1 |
| functional `T(x)`, typedef names too (`float(i)`, `int32(f)`) | 0 |
| a cast in a macro's argument or body | +1 per expansion |
| a cast in a dead `if (0)` arm, a default argument, a global's initialiser, or a constant operand (`(float)1`) | +1. The front end counts it wherever it parses it |
| a cast in an inline body, in the class or free, never called | +1. So a header inline's cast is +1 in every unit that reads the header |
| a cast in a function template's body | 0, and still 0 once it's instantiated, as the instance is compiled at the unit's end |

So every C-style and named cast costs one, and only the functional form and template bodies are free. The macro row
is what [11-19-2311](2026-11-19-2311-a-macros-cast-is-one-symbol-from-its-site-on-so-it-reaches-only-the-fragile-functions-after-it.md)
saw for `CLEAR_REFERENCE`. crX's `symcount.py` doesn't price all of them: its `is_cast()` only takes a type that starts
`C[A-Z]`, `e[A-Z]`, `RW`, `Rw`, `Rp`, `uint`, `int`, `bool8`, `float` or `tColour`, or ends `_t`. Casts to `Int32`,
`UInt32`, `Int16`, `UInt8`, `Int64`, `Char`, `AnimationId`, `AssocGroupId`, `RsKeyCodes`, the `TTask...` types and
`(char *)` aren't counted. That is 83 lines in the 15 fragile units cpy listed (Stats 12, carctrl 16, train 9,
Init_overlay 7, ControllerConfig 7, EventHandler 10, and others), so cwpredict misses those ±1s. The tool wasn't
changed.

To tell a backed cast from an unbacked one, read libGTASA's conversion column. r15c puts an explicit cast's conversion
at its operand's column, not at the cast's bracket, just as an implicit conversion sits where the converted expression
starts
([11-23-0656](2026-11-23-0656-an-implicit-conversion-sits-where-the-converted-expression-starts-so-conversions-and-widening-loads-are-column-anchors-besides-the-operators.md)).
So written-out cast text moves every column after it right by its length, and libGTASA's columns show whether it was
there. cpy's `castcls.py` (`~/.cache/gtasa-pc/fm/cpy/kit/`) splices each function that holds a cast, with and without
it, and reads the cast line's columns against libGTASA's. That needs code after the cast. Inside a macro's argument
everything is at one column, and a switch operand or a bare `x)` ahead of a condition's compare has nothing after it.
cpy listed 1,086 casts in the 15 fragile units and classified the 157 that aren't pointer casts:

- **Backed** where the columns need the text. In `CCamera::ImproveNearClip` (516b20), libGTASA's row 17314 has the
  `vcvt.f32.s32` at :25 and the `vdiv` at :28 (both re-read). Under r15c, `nearestDist = (float)nd / 100.0f;` gives
  exactly those, and `nd / 100.0f` gives :18 and :21. Also backed are the DW_* cameras' `(float)(curTime - start) /
  (float)(end - start)` (seven sites), Stats' `UpdateRespectStat` `(Int32)` pair, and gangwars'
  `TerritoryUnderControlPercentage` `(float)`.
- **Unbacked** where the columns are the cast-free text's. In `CHandShaker::Process` (50d930), `twitch`'s DIE is on
  17445. On that row the conversions of `twitchFreq` and of the product are at :17 and the `vmul` is at :27, and the
  inlined `GetRandomNumberInRange` is called from 17447, whose compare is at :6. One tab in, `\tint32 twitch =
  twitchFreq*timeExpiredScale;` puts `twitchFreq` at 17 and the `*` at 27. No `(int32)` fits :17. `twitch`'s list is
  [+0x22a,+0x22c) in R0. The splice of the cast-free text gives that list, every row on those three lines and 956/956
  bytes, where the old text gave `twitch` no location. In `CTrain::SetTrainCruiseSpeed` (6f5e50), the `vcvt.u32.f32` is
  at 2579:34 and the store at :32, so the `(UInt8)` cast wasn't there (with it, r15c puts the conversion at :41). In
  `CTrain::ProcessControl` (6f86a0), both station-stop tests (rows 930 and 948, the condition at :14) have the add of
  8000 or 12000 at :94, which is the cast-free `iStopAtStationDuration + 8000` four tabs in. The two `(UInt32)` casts
  went.
- **Pointer casts** (the other 929) are mostly ones C++ needs: downcasts from `CEntity *`, `CTask *`,
  `CEvent *` or `RwObject *`, `void *` or an int to a pointer, `REGISTER_REFERENCE`'s `(CEntity **)&`. Those are backed
  by the types. Some may be redundant, such as `(RwV3d *)&v` of a CVector and `(char *)` of a string literal, but
  libGTASA puts those arguments' loads at the call's column, so the rows can't see them.
- **Undetermined**: the rest. These are PC-only code that doesn't compile in Android's file, `MAX`/`MIN` arguments,
  switch operands, and lines that differ.

cpy landed the backed `(float)nd` and took the tag off it. It paid for it by removing CHandShaker's `(int32)`: no
Camera.cpp key lies between the two (gHandShaker is declared above both, and ArrestCamOne's `"BUSTED"` literal is below
both), so Camera's keys don't move. It also removed train.cpp's three unbacked casts, all with the same bytes
(Camera.cpp:4908, 5234, 5391; train.cpp:767, 1717, 1731 on main 4365b7fd8). crX's cwprobe kept every fragile
function at 0, and Camera's room stayed -12..+0.

cpy left one lead, and it turned out the other way. General.h's int `GetRandomNumberInRange` had `return min +
(int32)(num * (max - min));`. In CHandShaker's inlined copy, libGTASA's general.h:145 has the `subs` of `max - min` at
:28, its conversion at :23, the `vmul` at :21 and the float-to-int conversion at :16 (re-read). cpy read those as the
cast-free `min + (num * (max - min))` two tabs in, which would have made removing the cast a -1 payment in every unit
that reads General.h. gnr (#4004) spliced each candidate into Android's General.h. The header is indented one tab, so
:16 is the bracket after a 7-character cast in `\treturn (int32)(num * (max - min)) + min;`, and the cast-free text
makes the add a float one (`vadd`, then `cmp #2`), which isn't libGTASA's code. So the cast is backed, and only its
place changed: the return is now the cast first and `+ min` last (General.h:46), with the same symbols and bytes. Where
dropping a cast changes the arithmetic, a column fit can't rule the cast out, so check the code as well. gnr fixed the
`is_cast()` gap above in a private copy of the counter, not in tools/: `~/.cache/gtasa-pc/research/crY2/`
(README-crY2.txt). It reads the type names from the headers (src/, the RW SDK's d3d9 headers and the DX9, Platform SDK
and CRT typedefs, 25,212 names) and from each file's own typedefs, and no longer counts `if (CClass::flag)` or an
`if (`/`while (` bracket as a cast. That prices 1,741 more casts over src/, and its key moves were right on 80 of 80
il-dump probes where crX's got two of four edits wrong. gnr's calibration also found that in VC6 (the RW .c files) a
cast costs +1 as well; a cold run's first-time costs hide it, so calibrate warm.

cpy's table of every cast in the 15 fragile units is `~/.cache/gtasa-pc/fm/cpy/casts.jsonl`, and the verdicts are in
`cls-cam.jsonl` and `cls-rest.jsonl` there.

**A cast in a header inline is paid in every unit that reads the header (cpy2, #4043).** cpy2 redid cpy's inventory
with crY2's counter and added the 78 cast lines in header inlines that the fragile units read. Six were unbacked, and
removing them gave the same bytes. libGTASA's headers are tab-indented, so each one-line inline was read by its token
starts at one offset (re-read):

- train.h's `CTrainNode::SetCoorsX/Y/Z` have, on train.h:44-46, the member's address at :57, the `strh` at the `=`
  :63, the conversion at the operand :65 and the `vmul` at :70. In `\tvoid SetCoorsX(float Coor) { CoorX = Coor *
  8.0f; }`-shaped text those are gaps of 6, 2 and 5, which is the cast-free line. With `(Int16)(Coor * 8.0f)` the
  operand is 10 columns after the `=`. `SetLengthFromStart` has the `=`, the operand and the `*` at train.h:51 :103,
  :105 and :112, again 2 columns from `=` to operand (train.h:26-28, 33).
- WaterLevel.h's `CRenPar` constructor stores `m_FlowX`/`m_FlowY` with their `=`, operand and `*` at 112/113 :20,
  :22 and :28 in `CWaterLevel::WaterLevelInitialise`'s inlined copies, which is `m_FlowX = FlowX * 64.0f;` at one
  offset. The `(Int8)` form gives 9, 17 and 24 (WaterLevel.h:69-70).

Each removed cast was one symbol fewer in every unit that reads the header after it. Camera.cpp's keys are all in its
own body, so the six gave Camera 6 symbols of upward room (-12..+0 became -6..+6), and train and Init_overlay moved
too. carctrl didn't, as its keys come before train.h. cpy2's `kit/hcast.py` lists a unit's header casts with their
place in its include stream, so you can see which keys a header cast is in front of. The rest of the 78 are backed
(cargen.h's SetX/Y/Z at +1, General.h's, Vehicle.h's `GetBodyDirtLevelUInt8`) or undetermined, where libGTASA's line
has another shape.
