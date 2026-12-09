# .bss starts at 8e3ee0, inside the bytes the file has for .data

Family: data

**Symptom:** a file's `.bss` comes out in the original's order (bss-order.py), but data-coverage.py says every byte of
it differs, and data-rows.py won't place it. The section is between 8e3ee0 and 8e4000, where asm/ has it in
asm/data as zeros (IplStore.cpp's at 8e3ef8, Building.cpp's header constants at 8e3ee0, eecdstream_osw.cpp's from
8e3fe0, which runs on into asm/bss).

**Try:** nothing in the source: the section does start at 8e3ee0 (below), and since dat8 build.py's matching build
starts `.bss` there and data-coverage.py reads `.data`'s trailing zeros as uninitialised.

**Why:** Microsoft's linker puts `.bss` at the end of `.data`, and the exe has no section of its own for it. `.data`'s
initialised bytes end with delayimp's data at 8e3ee0 (the last byte that isn't zero is 8e3ed7), and the file has
zeros from there to its file alignment at 8e4000, which gen-asm.py took for `.data`. data-coverage.py takes a `.data`
section's zeros at the end of its raw bytes as uninitialised now, and build.py's matching build starts `.bss` at
8e3ee0, with 008e3ee0_unk_8e3ee0.asm moved to asm/bss. ld doesn't mind an output section that isn't page-aligned, and
fix-pe-header.py gives the exe the game's section headers anyway, so the file comes out the same (dat8, 2026-11-20).
