# 2026-11-11: the block at 84e220 is Physical.cpp's, not Placeable.cpp's

**Done:** `84e220`-`84e2c0`, six header-constant initialisers recorded under Placeable.cpp since #1179, are now recorded
under Physical.cpp. Physical.cpp already gets the constants through its headers. Placeable.cpp no longer includes
Camera.h and handlingMgr.h, which it had only for this block, and its functions still match.

**Why:** the block's constants (863b4c) come right after Pad.cpp's `.rdata` and right before Physical.cpp's own
`BILLS_EXTENSION_LIMIT` (863b58). In `.bss` the block (b7421c) follows Physical.cpp's function statics and comes before
Placeable.cpp's plain `numMatrices`, and a file's plain globals come before its block
([symptoms](../symptoms/2026-11-11-0730-plain-globals-come-before-a-files-header-block-in-bss.md)).

**Learned:** after deleting Placeable.cpp's rows and restoring the six asm files, `try-func.py --accept` from Physical.cpp
wrote the `config/matched` and alias rows but no `config/labels` rows. The link then failed on `.CRT$XCU`'s references to
`sub_84e220` and the rest, so the six label rows were added by hand.

**Next:** nothing more here.
