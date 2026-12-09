# 2026-11-16: twenty-two never-attempted stubs of Control, Core and four other files, as free functions (dec1)

**Done:** the stubs below, none of which had a draft or a row in config/matched (the full list by kind is in
2026-11-16-2108-dec1). Each is a free function with its placeholder name, appended at the end of its file so no symbol
moves ahead of anything already there, and tagged FAKEMATCH under one cleanup issue per file, in #2887's form:

| File | Functions | Issue |
|---|---|---|
| streaming.cpp | 406cd0, 407140, 407340, 407350 (`ret`) | #2901 |
| pathfind.cpp | 452f90 (`ret`) | #2902 |
| phones.cpp | 453df0 (`ret`) | #2903 |
| script.cpp | 4633d0 (`return 0`), 4634f0, 463530, 4650e0 (`ret`) | #2904 |
| script8.cpp | 48e8d0 (`return 0x7FFFFFFF`) | #2905 |
| tag.cpp | 49cc10 (`ret`) | #2906 |
| EventHandler.cpp | 4b8760 (`return 0.75000006f`, the float 0x3f400001) | #2907 |
| AnimManager.cpp | 4d38d0 (`return 0`) | #2908 |
| Fire.cpp | 538b20 (`return FLT_MAX`, written `3.402823466e+38f` as Fire.cpp has no `<float.h>`) | #2910 |
| Game.cpp | 53c530 (`ret`; the bytes of `std::_Destroy<const CTask *>`, which #2498 placed at 53c4f0) | #2911 |
| Main.cpp | 53d480, 53d5d0, 53d5e0 (`ret`) | #2912 |
| Pad.cpp | 53fb40 (`ret`), 541a60 (`return true`) | #2913 |
| TimeCycle.cpp | 55f450 (`float f(float x) { return x; }`) | #2914 |

**Identity:** nothing in the exe refers to any of them (no call, no vtable slot, no label in config/labels), and
asm1's and asm7's scans of libGTASA's CUs (2026-11-15-2038, 2026-11-15-2241) found no unemitted declaration with a
fitting body for these, so all keep their placeholders, and their parameter types (`int`, `float`) are guesses, which
each issue says.

**Next:** FrontEnd, Peds and the rest (the next PR).
