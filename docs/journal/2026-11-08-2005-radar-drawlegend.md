# 2026-11-08: CRadar::DrawLegend

**Done:** `CRadar::DrawLegend` (5828a0, #184) matches. It's in `src/Game/FrontEnd/Radar.cpp`, after `DrawCoordBlip`. The file now includes `font.h` and `text.h`.

**Learned:**
- PC's prints each entry's name (`LG_01` to `LG_67`, through `TheText.Get`) 20 pixels to the right of the icon and 3 down. A 64-case switch on `legend_list_num` picks it. The icon code is Android's.
- The `aLg_NN` labels are the strings' own names here, but the cases still have to be in the order the original lays out their code, and that isn't the sprites' order. The string literals go into `.rdata` in the same order, so a wrong order shows as "data at 8669xx differs" before any instruction does. Reading each case's `push` target out of the jump table at 5831d8 gives the order.
- Original bug: the five sprites without a name leave the text pointer unset, and PrintString still gets it. cl gives it the y position's argument slot, so the default case loads that.

**Next:** Radar.cpp's asm still has the drafts, `nullsub_343` (585fe0) and the placeholders `sub_588800` to `sub_588840`. I haven't looked at those, and the placeholders may belong to the next file.
