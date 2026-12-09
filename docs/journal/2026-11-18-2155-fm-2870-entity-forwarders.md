# Entity.cpp's forwarders to nvc and sub_5d72c0 (#2870): notes only

Refs #2870. The FAKEMATCH tag stays. Time ran out before a full set of gates could run.

**Names.** Nothing names the two inlines. Android has no call at either place: `CEntity::CreateRwObject`'s atomic case
ends at `CTagManager::ResetAlpha`, and `PreRender` ends its block at `IncreaseAlpha()`. Android has no `nvc` or
`sub_5d72c0`, and its CustomBuildingDNPipeline.h and CustomBuildingRenderer.h declare nothing like them. In the repo, the
names appear only in `functions.csv`, `labels`, `link.txt` and `matched` (as placeholders), and in two journal lines. So
the placeholders stay, because a new name would be invented.

**Where the original defined them.** cl 13 emits a file's inline copies in definition order. Our
`build/src/src_Game_Core_Entity.obj` lists `CMaths`/`CVector`/`CMatrix`/`CSimpleTransform` first,
`CPlaceable::HasFullTransform` at 31, and the forwarders at 125 (after glass.h's inlines, where Entity.cpp defines them).
The original's Entity.cpp run is 5327c0 `sub_5327C0`, 5327d0 `sub_5327D0`, then 5327e0 (HasFullTransform), then
5327f0 `CRect::includePoint`. Everything before HasFullTransform in our list is kept by earlier files. So the original
defined the forwarders in a header that Entity.cpp read **before Placeable.h's bodies**. Entity.h reads `<rwcore.h>`,
Game.h and Placeable.h first. None of those has RpAtomic or RpClump, so either PC's Entity.cpp included a pipeline header
ahead of Entity.h, or one of those early headers was different on PC.

**Variants**
1. Both inlines (with the nvc and sub_5d72c0 declarations) moved to the end of `Pipes/MBR/CustomBuildingDNPipeline.h`,
   removed from Entity.cpp. The full `build.py` **matches**, with no count-fragile flips in the units that read the
   header (ColTriangle.h users, Object.cpp, PostEffects.cpp, Shadows.cpp, skidmarks.cpp, Heli.cpp and others).
   The copies now come out at 80/81, still after HasFullTransform, so this doesn't give the original's order either.
   `try-func --all` was stopped partway through, with no failures among the functions it reached; the other gates weren't run.
   Not landed: it moves the definitions to a header the order evidence doesn't support, and the names are still placeholders.

**Next to try:** include `Pipes/MBR/CustomBuildingDNPipeline.h` (holding the forwarders as in variant 1) ahead of
`Entity.h` in Entity.cpp. That would put the copies ahead of HasFullTransform, as in the original. It changes only
Entity.cpp's own symbol numbers, so check Entity.cpp's functions and then the full build. Names still need a source.
