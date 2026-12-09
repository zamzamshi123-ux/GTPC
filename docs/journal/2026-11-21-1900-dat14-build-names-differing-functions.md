# 2026-11-21: dat14, build.py names the functions a failing build differs in (#2746)

**The caveat dat13 left:** for a count shift, try-func said "matches" for 55a210 and 5f7800, and only the full link
showed a flip. It isn't try-func. build.py prints a failing build's differences as file offsets, and `.text`'s offset
is its address minus 0x400c00. Read as addresses, the flips in 55a780 and 5f8180 land in the function before or near
each: 0x15a210 is 55a210's address, but the byte is 55ae10, in 55a780. try-func compares the right functions and says
55a210 and 5f7800 match, which they do.

**Checked:** three declarations ahead of PedGroup.cpp's includes. On a matching build, try-func fails 5f8180 (two loads
swapped at 5f8466). The full build differs at offset 0x1f7867 (5f8467). Against that failing build, try-func says
0 failed, as it compares with the build. With deps/compact/gta_sa_compact.exe copied over build/gta_sa_original.exe,
it fails 5f8180 again. Three plain globals defined after the includes flip nothing, as the fragile symbols are in the
headers ahead of them.

**Done:** after the offsets, build.py prints each differing function (or section and address) and how many of the
bytes are in it, from config/functions.csv: `5f8180 ZNK33CPedGroupDefaultTaskAllocatorChat20AllocateDefaultTask: 3
bytes`. decompiling.md's count-fragile section says how to read it.
