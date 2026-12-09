# 2026-11-18: hd36, `_rwdseg` from source (#2746)

**Done:** the first data section linked from an object instead of `asm/`. `config/data/<unit>.csv` has a row per data
section to place: its address, source, a symbol at its start, size and fill. `build.py` names that section of the
object `.d<address>`, keeps its symbols the object's own and places it where the `asm/` file with a row at its start
was, as it does functions. `_rwdseg` is `baprocfp.asm`'s two words, `_rwFPUCtrl` and `_rwFPUSaveState`. Its asm file
and the two `__local_` aliases are gone (`git ls-files asm/` 237 to 236).

**Learned:** the section's other 0x1f8 bytes are its file alignment's zeros, so placing the 8 bytes last in the section
gives the original's bytes, with nothing else to do. The section's header comes from `config/pe-header.bin` anyway.

**Decided:** data is placed by address and by section, as functions are, so ld's order never matters. A source with
data rows has to have a function placed from it, as its object is readied with them. That's enough for now: every data
section that's moved so far belongs to a file whose code is matching.

**Next:** `.rsrc` from a resource script, then the import tables.
