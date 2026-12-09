# An IL line record takes one byte of line below line 128 and three from 128 on, so a .pch-gap hold depends on the file's line numbers, not only its order

Family: tools

**Symptom:** a definition order backed by libGTASA's DWARF and Android's text puts every copy of a unit in place but
one, and the one left is a precompiled inline whose `.pch` offset sits a few dozen bytes below its caller's `ex`
offset ([11-25-1428](2026-11-25-1428-a-precompiled-inline-holds-its-caller-when-its-offset-in-the-creators-il-is-past-the-callers-offset-in-the-units.md)).
plc met it in Placeable.cpp (#3750 [7240901153](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7240901153)).
libGTASA's order (also Android's, and own18's trial t3) puts the destructor right after the constructor (libGTASA's
Placeable.cpp:387 and :394), where it waits on RemoveMatrix and comes out where the original has it. Ours has it last,
at src/Game/Core/Placeable.cpp:383. The destructor's 237 bytes of IL then come ahead of FreeStaticMatrix, whose key
goes from 18,594 to 18,831. That's past `CMatrix(float)`'s `.pch` offset of 18,771 (/O2 `.pch` 050705fc0f440dfa on
main 694d8103f; 6a2f24a0de574344 before #4332, at the same offset), so FreeStaticMatrix waits, and the pair
FreeStaticMatrix / `??0CMatrix@@QAE@M@Z` comes out reversed.

The bytes that decide it aren't all code. cl 13's IL has a line record before each statement, `4f 01` and then the
line: one byte below line 128 (`4f 01 0a`) and three bytes, `80` and a u16, from 128 on (`4f 01 80 71 01` for line
369). Whole records are 3 and 5 bytes. So blank lines, comments and brace style move every later key. Whitespace-only
scratch compiles of the DWARF order (inc5's `uc.py` against the /O2 `.pch`; plc's files `fm/plc/s/*.cpp`, with the
orders in `*.order`):

| text | lines | FreeStaticMatrix key | against CMatrix(float) at 18,771 | out of the original's order |
|-|-|-|-|-|
| b0, main | 391 | 18,594 | below | 2 (`~CPlaceable`, `??_G`) |
| d1, libGTASA's order | 391 | 18,831 | 60 above | 1 (`CMatrix(float)`) |
| x1, d1 with blank lines dropped | 367 | 18,801 | 30 above | 1 (`CMatrix(float)`) |
| x2, x1 with braces folded onto their lines | 310 | 18,596 | below | **0**: the whole object in order |

**Try:** when one pair stays reversed under a backed order, measure the gap with the unit's `ex` keys and the /O2
`.pch` (not the /Od one:
[the three `.pch` file](2026-11-28-1540-build-pch-keeps-three-pch-files-per-header-digest-and-the-od-one-is-written-last-so-name-the-o2-one-by-pch-path-and-read-waits-py-as-gaps.md)),
and count what of it is line records. A gap of a few dozen bytes can be all layout. x2 is a black box, not a fix: its
layout isn't house style and nothing backs it, so plc landed nothing. A layout chosen to hold an emission order is the
same kind as the invented constructs of the 12:43Z ruling (#4323). Three things follow:

- **own18's bound was 56 bytes off.** It put the original's `CMatrix(float)` above about 18.8k, reading 18,715 on the
  /Od `.pch`. On the /O2 `.pch` it's 18,771, a gap of 60, not 116 (#3751
  [7240901385](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7240901385)). The original's
  `CMatrix(float)` sits at least 61 bytes later than ours, relative to the unit's own IL. With libGTASA's line numbers
  (its GetNumFree at :128, ours at :85) about 35 more records take 3 bytes, and the bound is roughly 18.9k.
- **It pulls against hld3's gaps.** fluff's CEscalator() (key 24, inlining `CMatrix()`) and IplStore's GetPosition
  (inlining GetTranslate) want matrix.h's bodies earlier, while Placeable wants `CMatrix(float)` later, and libGTASA
  has both constructors in the class (its matrix.h:67 and :74; ours has `CMatrix(float)` at
  src/Game/Maths/matrix.h:29). No single shift of matrix.h in the `.pch` fits all three, so at least one of them isn't
  a plain offset fact ([the 0x438 reserve file](2026-11-28-1157-fluffs-and-weaponinfos-first-records-sit-below-the-pchs-0x438-reserve-so-no-pch-that-holds-cvector-or-cmatrix-keeps-them-in-pass-1.md)).
- **Bounds from a unit's keys assume its line numbers.** Our files aren't laid out as the original's, and nothing in
  gta_sa.exe gives PC's line numbers, so a bound read off a pass-1 body is soft by the line records ahead of it.

**The rule, exactly** (lnr, #3751 [7241884771](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7241884771),
black boxes in zsrv's scratch `fm/lnr/bb/` from `fm/lnr/gen1.py`, parser `fm/lnr/kit/ilrec.py`). Each box is
`int g;` and `void f1() { g = 1; }` on lines 1-2, blank lines, and `void f2() { g = 2; }` on line N. The records in
its `ex` stream:

| N | f2's record | the end-of-file record | `ex` bytes |
|-|-|-|-|
| 127 | `4f 01 7f` | `4f 01 80 80 00` (128) | 829 |
| 128 | `4f 01 80 80 00` | `4f 01 80 81 00` (129) | 831 |
| 65535 | `4f 01 80 ff ff` | none (65536) | 826 |
| 65536 | none | none | 821 |

- A record is `4f 01` and the line: one byte below 128, and from 128 on `80` and the line as a little-endian u16. So
  it's 3 bytes or 5, and there's no further step: 255, 256, 16383, 16384, 32767 and 32768 all cost 5. Lines from
  65536 on get no record at all, which no file of ours reaches.
- Blank lines and comments cost nothing themselves: 125 `// c` lines (c128) or one `/* */` block (k128) in place of
  the blank lines give b128's IL byte for byte. They act only through the numbers of the records after them.
- `#line` counts: the record carries the presumed line. Physical line 4 under `#line 200` costs 5 bytes (p200), and
  physical line 200 under `#line 5` costs 3 (q5).
- Every line inside a body that has a token gets a record, from the opening brace's line on: a brace on its own line,
  each continuation line of a statement, a declaration with no initialiser. Tokens on one line share one record. So
  `g = 2; g = 3; g = 4;` in one line has 4 records fewer than the same three statements on three lines with `{` and
  `}` on their own (s1 against s3): 12 bytes below line 128, 20 above it.
- One more record follows the last line of the file. It comes after every body, so it moves no key.

So folding lines takes 3 or 5 bytes off every later key per line, and renumbering only turns a 3-byte record into a
5-byte one, +2 per record that crosses line 128. The parser accounts for plc's Placeable steps to the byte: d1 → x1
is 15 records × 2 = -30, and x1 → x2 is 35 records fewer, -205.

**libGTASA's line numbers flip no hold.** lnr read 34,761 definition lines from libGTASA's DWARF and matched 8,981
bodies in 294 .cpp files and 2,824 in 125 headers to ours (`fm/lnr/kit/dwdef.py`, `anchors.py`). No file has our numbers. In the
median file 0% of the bodies are at our line and 4% at a constant offset, and libGTASA's files are about 1.76 times
as long (median +203 lines per .cpp, +36 per header). The order agrees: the median file's definition pairs agree
1.000, so we follow the DWARF's order, not its lines. Then lnr's `sim2.py` (hld5's predictor) moved every record of
our IL and of the `.pch` to the line libGTASA has for its function and recomputed every key, for 351 units:

- own keys move by a median of 230 bytes (at most 1,458, in Pools) and `.pch` keys by at most 424. 994 of the `.pch`'s
  1,199 records are below line 128 with our lines, and 517 with libGTASA's;
- the named precompiled-header gaps are 5-18 KB. Ours → libGTASA's lines: WeaponInfo
  13,284 → 13,340, cover 8,885 → 8,895, fluff 18,603 → 18,647, watercannon 7,485 → 7,507, IplStore 12,585 → 12,565,
  Physical 9,970 → 10,022, StencilShadows' TransformIntoWorldSpace 5,174 → 5,230. Most move the wrong way;
- of the 292 bodies the predictor has waiting on a `.pch` body, 5 are within 500 bytes (font's PrintString 67,
  restart 182, EventHandler's and PedIntelligence's IsOutOfTime 375 and 382, loadingscreen's RenderSplash 412), and
  none flips. RenderSplash has since come into place through its own file's text, not its lines (#4338, [the `.pch`
  change file](2026-11-28-1901-a-precompiled-header-change-reopens-the-holds-it-moves-so-re-read-the-units-whose-gaps-it-crossed-and-their-backed-orders.md));
- the predictor's distance from the original's order stays at 1,238, and 0 holds flip. Our own predicted order
  changes in 47 units (1,692 → 1,765 from our real order), none of them nearer the original;
- Placeable gets worse. With libGTASA's lines FreeStaticMatrix's key goes 18,831 → 18,961 and `CMatrix(float)`'s
  18,771 → 18,819, so d1's gap goes from -60 to -142. Only fewer records fit: x2 goes from +175 to +7. And libGTASA's
  Placeable.cpp is longer than ours (its last definition at :590, ours at :383), so its text wasn't compact either.

Nothing in gta_sa.exe gives PC's lines: it has no game `__FILE__` or `__LINE__` strings, only RenderWare's `$Id`
lines. So a layout at libGTASA's lines would be a free parameter fitted to keys, and it would buy nothing: about
250,000 blank lines in .cpp files and 20,000 in headers for 0 holds. lnr posted the question (backed or steering?)
undecided, and sum12 listed it for the maintainer as one that can be dropped (#3296
[7243038533](https://github.com/Almamu/gtasa-pc-matching/issues/3296#issuecomment-7243038533)). The `.pch` tension
stays as plc found it: Placeable wants matrix.h's `CMatrix(float)` later, or fewer records of its own, while fluff,
IplStore, cover, WeaponInfo and watercannon want CVector's and CMatrix's bodies 7-18 KB earlier, and lines give
neither. Kit: `fm/lnr/kit/` (`ilrec.py`, `dwdef.py`, `anchors.py`, `adjust.py`, `sim2.py`).
