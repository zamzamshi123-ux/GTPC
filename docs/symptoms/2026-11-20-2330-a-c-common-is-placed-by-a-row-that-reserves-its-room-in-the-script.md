# A C common is placed by a row that reserves its room in the script

Family: tools

**Symptom:** a RenderWare file's uninitialised global (`RwFreeList RtAnimAnimationFreeListSpace;` in rtanim.c) is a
common: it has no section in the object, so data-rows.py had nothing to place and its bytes stayed in asm/bss. An
initialiser would make it a section, but in the file's own `.bss`, where the original doesn't have it: MS link laid
the original's commons out after every file's `.bss` (c9b0a8 on).

**Try:** give it a row of config/data/ like any section's (address, source, the common's name, its room). build.py
(since dat10) sees that the row's symbol is a common of its object and writes `__placed_d<address> = .; . =
__placed_d<address> + size;` there, with no input section. The common itself goes where config/aliases already sends
it (`"_RtAnimAnimationFreeListSpace" = "unk_c9b8e0";`), and the asm's label is a row of config/labels on the base, so a
script definition stands in for the common and ld gives it no room of its own. data-rows.py places commons this way:
it takes the common's name as the row's symbol, but only in the linker's commons area (c9b0a8 on): a common found
ahead of it is inside a file's own `.bss`, which means the original's was an initialised global (rpmatfx.c's
`MatFXInfo`, rpuvanim.c's `rpUVAnimModule`). The room between two commons (the 28 bytes after RtAnimAnimationFreeListSpace's 36, before the next
32-aligned one) can be the row's, as a section's zeros are.

A library's commons go the same way (lib12, 2026-11-21): a row of `config/libraries/<library>-data.csv` with section
`0` (COFF's number for a common symbol) names the member and the common, and its size is the room up to the next one.
libraries.py checks the member has that common and that it fits, and build.py writes `__placed_f<address> = .;` and
the room; the common's name in the placed code is the references' label (`___pioinfo` -> `unk_c9c300`), which the row's
label puts on that base. The C runtime's 37 at c9c080-c9e000 are placed so. Their order is each member's commons last
first in its symbol table, the members in the reverse of their code's order (mbctype.obj's first, crt0dat.obj's last),
which says where the two that nothing reads are: sbheap.obj's `___sbh_initialized` (c9c2d4) and longjmp.obj's
`__setjmpexused` (c9c408).
