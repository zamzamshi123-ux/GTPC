# Three runs of zeros asm/ keeps, and the delay-load names' padding, are the linker's own

Family: tools

**Symptom:** under `link7.py --emulate-order`, Building.cpp's first `.rdata` (`_Iosb` constants at 85839c) came
out 0x10 late and the game's whole `.data` 0x34 late. asm/rdata/00858378 (8 zeros) and asm/data/008a5a4c (0x34
zeros) were given to LINK as objects, and LINK writes both itself: its `.idata$5` is 0x37c bytes (the last DLL's
terminating zero, which the dump's IAT size of 0x378 leaves out) and its `.rdata` group starts at 858380, and it
starts the `.data` group at 8a5a80 after the last `.CRT$X*` entry ends at 8a5a4c whatever the first `.data` input's
alignment (streaming.cpp's, 4). asm/rdata/00858380's 0x1c zeros (858380-85839c) are not LINK's: without that object
Building.cpp's constants come 0x1c early. asm/rdata/008a1fa4 is LINK's `.didat$6`, the delay-load hint/name table,
byte for byte but for the pad byte after the odd-length names `DirectInput8Create` and `DirectDrawCreateEx`: the
original has `d` and `l` there, and LINK 7.0 wrote `R` in one link and `*` in another, so it's what was in the
linker's buffer.

**Try:** leave 00858378, 008a5a4c and 008a1fa4 out of a LINK link (`link7.py`'s `SKIPPED`) and write asm/'s padding
over the table's after the link (`postlink.py`'s delay names pass, which finds the table by its bytes with the pad
bytes masked and changes nothing in ld's link). Keep 00858380 until something accounts for its zeros.
