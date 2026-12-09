# 2026-11-23: post, the post-link passes as one post-build step, `tools/postlink.py` (#3737)

**Done:** `tools/postlink.py IN_EXE MAP OUT_EXE [--patched] [--objects DIR]... [--compact] [--keep-going]` runs, in
order, every pass that runs on the linked exe. Each pass keeps its own tool, and postlink.py only sequences them.
`build.py`'s `link()` calls its `run()` for both links, so the build is the same byte for byte (both sha256s).
make-patch.py's link goes through it too, with no SecuROM rows, as before.

The passes, as inventoried:

| Pass | Reads | Writes | Assumed of the linker | On LINK's output |
|---|---|---|---|---|
| iat (`tools/iat.py`, new) | asm/imports' IAT (db lines and labels), the import libraries (imports.py) | the IAT, at the link's own data directory 12 (or the game's, as ld's link has none) | that its IAT holds the dump's imports in its slots | refuses: 55 slots differ |
| securom (`securom.apply`) | config/securom.csv, config/rewritten.csv, asm/securom/, the map | each slot in place | ld: the map's `.f<address>` sections; LINK: each function's symbol in the map and its COMDAT in the object | all 204 rewritten where LINK put them |
| header (`fix-pe-header.py`) | config/pe-header.bin | bytes 0 to SizeOfHeaders (0x400) | SizeOfHeaders 0x400, and the original's section layout | applies; warns that the layout isn't the original's |
| truncate (in postlink.py, was inline in build.py) | the game's headers | the file's end | nothing | cuts LINK's file to the game's size |

The dual functions' patch isn't a post-link pass. The patched exe takes them from src/ in the link, as matching
functions are. What the patched exe does differently afterwards is run the SecuROM pass on only the 10 dual functions
the patch has no bytes for.

The trial, on `link7.py`'s plain matching attempt (`postlink.py build/link7/gta_sa.exe build/link7/gta_sa.map OUT
--objects build/src --keep-going`):
- **iat** refuses. KERNEL32 has 50 slots in another order than the dump's and USER32 has 5. The sets of imports are
  the same, and WS2_32's and EAX's ordinals check out against their import libraries. LINK writes a DLL's IAT in the
  order it pulls the DLL's import members, so this is the objects' references again, like the library members' order.
- **securom** rewrites 204 of 204, 185 of them away from their original address (moves, as for check-relocation.py).
  Against the compact exe's slots, 41 are equal after the pass and none before. 138 more differ in at most 32 bytes,
  which are pointers and branches into moved code and data.
- **header** applies. The game's headers describe another layout, as `_rwcseg`, `.rdata` and `_TEXT_HA` start 0x1000
  late and `.data` 0x3000 late.
- **truncate** applies. On a link with another layout it only cuts the file to the game's length.

**Learned:**
- build.py's two ld links are the same bytes before the passes: `build/obj/gta_sa.exe` equals
  `build/obj/gta_sa_patched.exe`. `postlink.py --patched` on the reference link gives config/gta_sa_patched.sha256.
  So one link gives both exes, which is what the IDE's step does (two postlink runs). build.py could drop its second
  ld link. That isn't done here.
- cl pads each COMDAT to 16 bytes with nops inside the section. A LINK map has no sizes, and a COMDAT's raw size is
  too long for the SecuROM pass (its tail check fails). `coff.code_size` is the size it needs, as build.py's trim
  uses.
- 4 of the 204 functions are inline copies that LINK took from another object than their source's (Physical.cpp's
  `CWorld::AdvanceCurrentScanCode` from streaming.cpp, and others). So a public function is looked up by name alone,
  and its size comes from whichever object the map names.
- LINK's delay-load hint/name table pads the odd-length names with `R` (DirectInput8Create, DirectDrawCreateEx),
  where the original has `d` and `l`. ld's build takes that table from asm/. A LINK build will need a pass for those 2
  bytes, or asm/'s table kept, unless LINK 7.0 gives the same padding from the same inputs.

**Next:** postlink.py's iat pass applies once LINK pulls KERNEL32's and USER32's imports in the original's order. Add
a delay-load names pass, or check whether LINK's padding byte is fixed. Have the VS.NET 2002 Matching configuration
(#3739, #3736) call postlink.py as its post-build step once LINK links the matching exe.

**Gates:** see the pull request.
