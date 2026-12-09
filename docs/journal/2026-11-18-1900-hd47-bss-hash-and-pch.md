# 2026-11-18: hd47, the `.bss` name hash, and the original's precompiled header (#2746)

**Done:** `tools/bss-order.py` has C1XX's name hash (`name_value`, `--hash TEXT` with no compile), checks every logged
value against it, `--explain` (the original's `.bss` of the file laid out with asm/'s labels between ours: runs of
buckets, what of ours would need an initialiser, the bucket range a name at each label we don't define could have, the
struct/class and file-scope variants of a member's name that would fit, `--candidate TEXT`), `--pch` (the file compiled
with `/FI` and `/Yu` of an empty precompiled header), statics found by their `__local_` names, and its hook copies a
name's text a byte at a time (the dword copy read past the end of a page and stopped script2.cpp's compile with C1001).
decompiling.md's "The order of a file's `.bss`" has both.

**Learned:**
- The hash is 10401292's: quickhash's one-at-a-time a dword at a time from 0xb170a1bf, the bytes left as signed chars,
  `* 0x19660d + 0x3c6ef35f`, then 1040120e's fold `(h ^ h >> 16) & 0xffff`. It gives all 2,434 values logged (names of
  1 to 12 characters, globals and decorated names); the bits above 16 are flags (the compiler's own names have 1 or 2).
  Found from the `and edx, 0xffff` beside the fold: 1040120e is the name table's lookup (`h & 0xfff` its own bucket).
- `= 0` statics come out in definition order after the plain ones (Clock.cpp's fourteen); dynamically initialised ones
  in an order that follows where their records were allocated (40 floats give a permutation that's mostly the same for
  any names).
- **The original was compiled with a precompiled header.** With `/Yu` of any header, even an empty one, the walk isn't
  the buckets': plain globals and members come out in reverse definition order. Clock.cpp's original order is exactly
  its (and Android's) definitions reversed with CClock declared in the precompiled header, all but two with it in
  Clock.h; every file's header constants come out in the original's order (`MIN_HORIZONTAL_ACCEL` ...
  `GAME_VELOCITY_CONST`), which no bucket order gives; Clock.cpp's code is the same byte for byte (`.debug$S` aside).
- A sweep of the game files whose `.bss` differs, plain against an empty precompiled header, counting the original's
  addresses out of order in the object: of 181, 162 closer to the original's order, 10 the same, 9 further; 102 come
  out wholly in the original's order with no change to their source; the steps back went from 774 to 274. A
  precompiled header changes the order inside the `.bss` sections data-rows.py has placed (which match in bucket order
  now), so a build with one has to be checked against those.

**Next:** a build with a precompiled header for the game's files (a flag for all of them, not per file: what the header
held is the open question, an empty one gets most of the order), then each file's definitions in the reverse of the
original's order, as replay.cpp's (decompiling.md).
