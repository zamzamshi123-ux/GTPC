# 2026-11-18: hd43, `.bss` placed where it can be, and what decides its order (#2746)

**Done:**
- `data-rows.py bss` placed 322 sections in 105 runs, 0x1ff8c bytes of `asm/bss` (its text 399,702 bytes to
  387,577; data 0x3b775c bytes to 0x3977d0). 121 found sections stay asm, as no name finds them in every build (a file's own `.bss` in a source with
  drafts).
- `data-rows.py` leaves C's commons alone: they have no section in their object, and a row for one stopped the build
  (`__rwD3D9ImmPool isn't in a data section of .../nodeD3D9SubmitNoLight.c`).

- check-relocation.py: 54 bytes it can't explain (29 on main). The new ones are tag.cpp's
  `mov edx, [a9a8b8 + eax*8]` (ten of them, 49ccc3-49d183): an array indexed from one element before its start, so
  the base falls in the 4 bytes of stunts.cpp's placed `MIN_HORIZONTAL_ACCEL` (a9a8bc), and the check's padding goes
  between them. main's 15 `.bss` bytes (baa264-baa26e) are gone, as that run is placed now. The build is the original's.

**Learned (the order of a file's `.bss`):**
- It's the front end's, not C2's: `gl` (il-dump.py `--keep`) has its data records in the order the object's `.bss`
  comes out in, while their symbol numbers are in definition order. C2 lays the section out in the order it reads them.
- It doesn't depend on the definition order, the reference order, the symbol numbers, declarations added before (3 to
  20,000 externs, 1,000 more globals defined, 300 more members in the class), the type of a global (int, char arrays,
  `struct T`/`class T` objects: each set keeps its order, and two sets interleave keeping both), nor on C or C++: C1
  (`_a`) and C1XX (`?a@@3HA`) give the same order for the same names, collisions included.
- It's a hash table's: 600 statics `vaa`..`vxb` make 469 groups whose order flips with the definition order, the rest
  never moves. Within a group the one defined last comes first. 469 of 600 means about 1,100-1,300 buckets.
- The name's scope is part of the key: `int a..z` at file scope, in `namespace C`, as static members of `struct C` and
  of `struct D` give four different orders.
- So does a class-typed static member's type name: `CReplay::Record` moves from last to fifth of eight when its type
  `CAddressInReplayBuffer` is a `class` instead of a `struct`, or is renamed `CAddr`. File-scope objects of class type
  don't move that way, which isn't explained yet.
- C2's own symbol tables aren't it: its 1,024-bucket table is keyed by symbol number (FUN_10707be2), and its name table
  (`(h>>16^h) % 16001` over `h = (h>>14 & 0x3fe00) ^ h<<9 ^ c`, FUN_107ab957) gives other orders. C1XX's hash template
  (quickhash.h: one-at-a-time from 0xb170a1bf, then `* 0x19660d + 0x3c6ef35f`, mod the table's size, FUN_1045d1a4)
  didn't fit the names, bare or decorated, at any size up to 70,000. C1XX's generic tables (size a ushort at +0xc,
  lookup FUN_10401ed2) take their hash from a function table at 10542520, and those hash pointers, not text:
  `(p >> 2) & 0xfff` (10401f0f), a word (104c4486), the key itself (104490e4, 1043fb60), sums of a record's fields
  (104faed7, 10477520). So the key is likely the address of the name's or symbol's record, which would explain why it
  follows the name but not how it stays the same when the definitions are reversed.
- replay.cpp, the example: the original has `m_VehiclePoolConversion`, `m_PedPoolConversion`, ...,
  `bAllowLookAroundCam`, `bPlayingBackFromFile`, `pStoredCam`, `Record`, `Buffers`, `Mode`, the header constants,
  `PlayerInfo`; ours `Buffers`, `bPlayingBackFromFile`, `Mode`, `m_VehiclePoolConversion`, `Record`, `pStoredCam`,
  `bAllowLookAroundCam`, `m_PedPoolConversion`, then the dynamically initialised ones. Eight static members alone in a
  test file give ours too, in any definition order. The original has statics between `m_PedPoolConversion` (97f838)
  and `bAllowLookAroundCam` (97fae0) that ours doesn't define.

**Next:** find the key in C1XX: the function that writes `gl`'s records and the table it walks (a debugger on cl
under wine, with a breakpoint on the gl writes, would be quicker than reading it). With the key, a tool can say which
definitions or names a file's `.bss` needs. Defining what has no definition (0xa2094 bytes) can go on meanwhile:
names from Android's text and the DWARF are what decides the order, so they have to be the original's.
