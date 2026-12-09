# 2026-12-02: HASP4 as one ML object with its imports in the IAT's order (lk3, #4820)

Part of #3736 (lk2's inventory, item 8). HASP4 stays asm (#2745's ruling), but it was one object, and asm/ had it as 77
(asm/text/00401000_MD5Init.asm to 00403d07_sub_403D07.asm). It called `GetModuleHandleA`, `GetProcAddress` and
`LoadLibraryA` by the thunks' undecorated labels, which LINK only joined to the import libraries' names by 3 weak
externals, which `placed_aliases` put after the 77th object, sorted, for KERNEL32's IAT order.

**Done:**
- The 77 files are one, `asm/text/00401000_MD5Init.asm` (the functions are contiguous, 401000-403d60, nothing between
  them): one `.text` segment, every public kept, the externs of what's now in the file dropped. It declares
  `_GetModuleHandleA@4`, `_GetProcAddress@8` and `_LoadLibraryA@4` first, in the original's IAT order, and calls them by
  those names: ML 7 writes its externals in the order they're declared (checked), and LINK meets an object's names in
  its symbol table's order. config/link.txt lists the one file.
- ld's matching link: thunks.py's object also names each jmp thunk as its import library does (`_GetProcAddress@8`),
  so it defines what the file asks for. Not in the non-matching link, whose import libraries define those names
  (relabelling config/import-thunks.csv's rows instead clashed with Kernel32.Lib's there).
- link7.py: `placed_aliases`' HASP4 case and `aliases_for`'s thunk lookup go.

**Measured:** build.py matches; `link7.py --matching` joins 6 names instead of 9 (the 3 left over are #4819's), with
the same compact and normal exes as before (f266d2df..., 1f6afc80...).
