# 2026-12-01: a symbols file for every build, from its own link (#4750)

**Done.** The user asked for the modding framework's addresses to be generated from each build's exe every time it's
built, so that the Linux port, the Windows exes and later versions all give the right values. First chosen as a C
header, then changed (user, 2026-12-01) to a plain `address name` file in export-symbols.py's format, with the build
on a first comment line. `tools/linksymbols.py` writes `<exe>.symbols.txt` next to each exe from that link's own
output, and every build runs it:

| Build | Run by | Read from | Symbols |
|---|---|---|---|
| compact and normal | `build.py` after both match; `link7.py --matching` (the IDE's Link7 configurations) | config/'s names (export-symbols.collect), checked against `build/obj/gta_sa.map` as export-symbols does, and the 469 other names ld's map lists | 24,927 each |
| NormalX32 | `link7.py --nonmatching` (and `build.py --nonmatching` once LINK is the default) | LINK 7.0's map, publics and statics | 25,687 |
| clang exe | `modernlink.link` (`modern.py --link`) | lld-link's map | 32,446 |
| Linux port i386 / x86-64 | CMake POST_BUILD on `gta_sa` | the ELF's .symtab (FUNC, OBJECT, IFUNC defined in a section) | 21,154 / 21,161 |

Each takes about a second at most. A failure says why and fails the build (build.py: "the exes match, but their symbols
files weren't written").

**Verified.**
- Matching: compact and normal files are the same but for the sha256; 18,951 of 18,971 src/ symbols' first 32 bytes in
  the normal exe equal their object's (relocations masked; the 20 others are COMDAT inlines LINK/ld took from another
  object). Both exes still match (no byte of either changes).
- NormalX32: 23,308 of 23,342 the same as their objects' (34 COMDAT picks). VC7's PDB crashes llvm-pdbutil, so no PDB
  cross-check there.
- Clang exe: 22,815 of 22,920 the same as their objects' (the rest COMDAT picks, and the D3D9/RWMBR renamed copies,
  where the plain name is the dispatcher's); 19,904 of 19,905 names at the PDB publics' address (the other a static of
  Entity.cpp sharing a name with Vehicle.cpp's public: both are listed).
- Data spot checks in all four PE exes: `CRenderer::ms_lodDistScale` reads 1.2f, `gfFireFrequencyVariations`
  {1.16, 1.08, 1, 0.92, 0.84}.
- Linux i386 and x86-64: every line agrees with llvm-nm; and in the game's own process (bwrap sandbox, no display), an
  LD_PRELOAD library resolved `CGeneral::LimitRadianAngle`, `CRenderer::ms_lodDistScale` and
  `gfFireFrequencyVariations` from the file plus `dl_iterate_phdr`'s load bias, called the first (7.0 -> 0.716815) and
  read the others' values before `main`: right in both.

**Decided.**
- Names are the linker's (the user's choice), so a mod uses the names of the compiler its build had: MSVC-decorated on
  Windows, Itanium on Linux. Several names at one address each get a line.
- The matching build reads config/ as well as ld's map, because ld's map doesn't list the asm's names (local to their
  objects): what's placed by config/ is what the build placed, and the map check keeps it honest.
- `export-symbols.py`'s plain output moves to `build/gta_sa.symbols.config.txt` (no build needed), so it doesn't
  overwrite the build's file; its Ghidra and x64dbg forms are unchanged.
- `build.py --nonmatching`'s ld link gets no file: its map has only src/'s globals, not the asm's names.
- The macOS bundle (Mach-O) gets no step yet.

**Next.** A Windows run of the README's example (the clang exe moves under ASLR; it was compiled, not run).
