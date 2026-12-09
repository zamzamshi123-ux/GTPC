# 2026-11-20: dat10, RenderWare's commons placed by rows (#2746)

**Done:** build.py and data-rows.py place C commons (symptom 2026-11-20-2330-a-c-common-*). Eight commons of six
RenderWare files are placed in the linker's commons area:
- rtanim.c's `RtAnimAnimationFreeListSpace`, `RtAnimInterpolatorInfoBlock` and `RtAnimAnimationFreeList` (dat9's
  lead, c9b8e0-c9bc24);
- bamesh.c's `meshModule`, rphanim.c's `RpHAnimAtomicGlobals`, rpuvanim.c's `RpUVAnimMaterialGlobals`;
- baresour.c's `resourcesModule` and baim3d.c's `_rwIm3DModule`.

- **build.py:** a row of config/data/ whose symbol is a common of its object (no section, external, a size) is
  checked against the common's size and reserves its room in the script: `__placed_d<address> = .;` and the size.
  config/aliases already sends the common's name to the asm's label, which data-rows.py's config/labels row puts on
  that base.
- **data-rows.py:** a common found with the original's size (data-coverage.py has found them since dat5) is placed
  by its name, the draft test aside: a draft has code but no common of its own. Only from c9b0a8 on (data-map.py's
  COMMONS): two more are found ahead of it, rpuvanim.c's `rpUVAnimModule` (c978f8) and rpmatfx.c's `MatFXInfo`
  (c9ab78), inside their files' own `.bss`. There the original's were initialised globals (dat5 found rpmatfx.c's
  section is the original's once `MatFXInfo` has an initialiser), so they stay for their files.
- `RtAnimAnimationFreeListSpace`'s row takes the 28 bytes after it, up to the next 32-aligned common, by hand.
  The asm file of those zeros is gone. The other cuts leave the commons area's unknown bytes in asm.

**Left:** the commons area's unnamed bytes, which no compiled object has as a common, and the CRT's.

**Gates:** see the pull request. data-coverage.py on 893444ba1 and after: `.bss` 0x6e90 bytes in 28 files to 0x6b1c
in 30 (the cuts split the commons area's two asm files); `.data` and `.rdata` unchanged.
