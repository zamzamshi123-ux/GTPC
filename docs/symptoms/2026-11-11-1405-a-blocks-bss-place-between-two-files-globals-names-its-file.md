# A header-constant block's place between two files' `.bss` globals says whose it is

Folded into docs/decompiling.md#constants-and-data on 2026-11-15.

Family: data

**Seen:** [plain globals come before a file's header block](2026-11-11-0730-plain-globals-come-before-a-files-header-block-in-bss.md)
settled four blocks that the `.rdata` alone left between two files, by reading the labels next to the block's stores in
`asm/bss` and the alias files that name them:

| Block | `.bss` around it | Whose |
|---|---|---|
| `855550` (MIN only, c815bc) | worldscan's `NumExtraBlocks` at c815b8, zonecull's `_cullZones` at c815c0 | worldscan.cpp |
| `855570`-`855610` (all six, c87ad0) | zonecull's `bMilitaryZonesDisabled` at c87acc, ClumpLoad's `gClumpInfo` at c87ae8 | zonecull.cpp |
| `854ff0` (MIN only, c73c60) | CMBlur's `pFrontBuffer` and `Drunkness` just before it | mblur.cpp |
| `854fd0` (MIN only, c73c4c) | gridref's block before it, CMBlur's globals after it | lightning.cpp, the one Android file between gridref.cpp and mblur.cpp |

In each, the block comes straight after the file's own plain globals, and the next file's globals start after it. All
four matched once the file included Camera.h (and handlingMgr.h for zonecull's six), and the build still matched.

**Also:** a block whose file already includes the headers can sit unrecorded: carai.cpp and Camera.cpp emitted theirs
(`8497a0`-`849840`, `84d610`-`84d6b0`) and matched with no change at all. Compare each file's initialiser keys
(`coff.Object(...).keys`) with `config/matched/` before working out a block's file.

**Try:** for a block with two candidate files, list the `.bss` labels round its first store before its `.rdata`.
