# 2026-12-03: check-relocation.py's moved link is LINK's (#4478, second of three)

**Done:** the moved link no longer goes through ld and build.py's script.
- `tools/check-relocation.py` links the matching build by LINK from link/gta_sa.rsp
  (`link7.link_response(name="moved", edit=padded)`), with a padding object of ML's after each object from the first
  of cl's on (410 of them): byte-aligned .text, .rdata, .data and .bss of 0x40 to 0x1c0 bytes, each section's start a
  public label. postlink.py's passes but the header run on build/link7/gta_sa_moved.exe, so the SecuROM pass rewrites
  every dual and equivalent function where LINK moved it (`link_layout`, from the moved map and build.py's objects).
  Addresses are mapped by the symbols both LINK maps have (public ones by name, static ones by name and object, each
  only if it's there once) and past each padding by its size (`padding_anchors`). It no longer needs binutils.
- What measuring it took, each a fix of the check, not of the game: the paddings are byte-aligned (a 16-aligned one
  took up to 15 bytes more after an 8-aligned .bss, ModelInfo.obj's, and the mapping went wrong past it); multiples of
  64, as D3DX's AMD SSE code in rpworld.lib is 64-aligned; paddings with nothing between them in a section take the last
  one's shift; `LOOP_ENDS` gains CSkidmarks::aSkidmarks (72051f and 720a93 compare with fields of the elements one and
  two past its 32), and `INDEXED_REACH` is 0x2000, as 4d9cd9 indexes gScriptBanksLookup from 0x1c20 bytes before it.
  ld's paddings were between asm/'s files and hadn't separated those from their arrays.
- Result: 0 bytes differ with no pointer to explain them, 0 aligned labels misaligned, 204 of 204 SecuROM functions
  rewritten where they moved. The address-like values that didn't move are those ld's check listed less eight
  (35/22/31/5/2 against 36/25/35/5/2): constants whose value the LINK map has no symbol at.

**Next:** retire ld: `--ld`, `link7.py --nonmatching --check`'s comparison with ld, and what only ld needs.
