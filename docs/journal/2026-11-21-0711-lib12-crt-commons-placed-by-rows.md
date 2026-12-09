# 2026-11-21: lib12, the C runtime's commons placed by rows (#2745)

**Done:** the C runtime's 37 common symbols at the end of `.bss` (c9c080-c9e000) leave asm/. `asm/bss/00c9c080_unk_c9c080.asm`
(0x1f80 bytes) is gone; its `config/link.txt` entry stays, as the script places the rows from there.

- **libraries.py:** a row of `<library>-data.csv` with section `0` is a common of its member: each is a slot of its own,
  checked to be a common of that member that fits its room. A member with only commons is read but not linked.
- **build.py:** such a slot is `__placed_f<address> = .;` and its room, in both builds (nothing else gives a common room
  once the asm is gone). Its label in the references (`___pioinfo` -> `unk_c9c300`, `__crtheap` -> `hHeap`) goes on
  that base, as `libraries.labels` already wrote it for any row.
- **The rows** (`LIBCMT-data.csv`): `mbctype.obj`'s seven, `initctyp.obj`'s two, `initmon.obj`'s two, `initnum.obj`,
  `sbheap.obj`'s eight, `heapinit.obj`'s two, `ioinit.obj`'s two, `cpu_disp.obj`'s two, `longjmp.obj`, `setlocal.obj`'s
  two, `wincrt0.obj`, `_file.obj`'s three and `crt0dat.obj`'s four. A row's room runs to the next one (the alignment
  before `__mbctype`, `___mbulinfo`, `__mbcasemap` and `__bufin`), and the last, `___mbctype_initialized`, to c9e000.

**Learned:**

- MS link laid the CRT's commons out by member in the reverse of the members' code order (mbctype.obj, whose code is
  last, first; crt0dat.obj last), each member's in the reverse of its symbol table. That says where the two nothing
  reads are: `sbheap.obj`'s `___sbh_initialized` at c9c2d4 and `longjmp.obj`'s `__setjmpexused` at c9c408.
- A common that some linked member defines (`__FPinit` in fpinit.obj, `__matherr_flag` in matherr.obj) has no room here.

**Gates:** see the pull request. data-coverage.py on eeb8045ec and after: `.bss` 0x23ec bytes in 11 files to 0x46c in 10; `.data`
and `.rdata` unchanged.
