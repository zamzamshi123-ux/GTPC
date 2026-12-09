# 2026-11-24: dat, RenderWare's data under LINK 7.0: skind3d9.c's rcsid and constants, and ML objects without .model flat (#3736)

**Done:**
- skind3d9.c defines the SDK object's `rcsid` (one zero byte), `One` and `Zero`, which nothing reads: VC6 emits them
  as the original's `{0, 1.0f, 0}` at 882cd4, and asm/rdata/00882cd4.asm goes (config/data has the row). The SDK's
  skind3d9.obj (rpskin.lib, reference only) has a `.rdata` of 0xc bytes with these bytes and those three names, and no
  relocation reads them. The original has the block right after rpskin.c's `.rdata` and before skind3d9plain.c's,
  where LINK puts skind3d9.obj's: it pulls it right after rpskin.obj. docs/data-left.md had rpskin.c or
  skind3d9plain.c.
- x86matvc.asm, x86matml.asm and baprocfp.asm don't say `.model flat`, and assume FLAT instead. ML 7 gives
  `.model flat` an empty `.text` and `.data`, 16-aligned, which the SDK's ML 6.15 objects don't have (theirs are
  `_rwcseg` and `_rwdseg` only), and LINK aligned the next object's `.data` to them: cpuext.c's strings came 0xc late at
  8e26e4. The objects' `_rwcseg` and `_rwdseg` bytes, relocations and symbols are the same either way.

`link7.py --emulate-order --compare`, section_drift (origin/main 73945a525, with PedFight.cpp's `.data` / after):
.data 98.16% from 8e26e4 / 100%. In `.rdata` the shift of 0xc at 882cd4 (asm/'s block, which LINK put ahead of
RenderWare's `.rdata` with the command line's data-only objects) is gone; section_drift's share stays about 30%
(30.06% / 30.04%), as asm/'s 85a32c comes first and what's past it is in place only by chance.

**Learned:** an ML 7 object with `.model flat` has empty `.text` and `.data` sections aligned to 16, and LINK aligns
to them though they're empty ([symptom](../symptoms/2026-11-24-0050-ml-7s-model-flat-gives-an-object-an-empty-text-and-data-aligned-to-16.md)).

**Gates:** all passed (build.py `matches`, original 23343eaae1b8ec10, patched equal, try-func --all 0 failed, --nonmatching --link-only built, check-relocation 0 unexplained, link7.py --nonmatching --check exit 0, gen-ide.py --check, check-build-tools.py 0 problems).
