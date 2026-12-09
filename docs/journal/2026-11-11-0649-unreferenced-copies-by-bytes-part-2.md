# 2026-11-11: 119 unreferenced inline copies from 4c0000 up, found by their bytes

**Done:** the second half of the byte sweep in
[part 1](2026-11-11-0641-unreferenced-copies-by-bytes-part-1.md): 119 placeholders from 4c4340 to 732140 match, each from a
compiled file that already emits a copy with the same bytes under one name, next to the copy. Nothing in `asm/` refers to
them.

**Decided:** the same filters as part 1 ([symptoms](../symptoms/2026-11-11-0641-unreferenced-copies-found-by-their-bytes.md)).

**Next:** the 63 candidates with no emitter nearby could be looked at one by one, by what the file next to each would
emit once more of it is translated.
