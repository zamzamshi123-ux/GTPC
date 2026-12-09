# 2026-11-09: the leftover header-constant blocks from 84fc20

**Done:** 65 of the 77 header-constant blocks from `84fc20` up that no branch had placed, 320 initialisers in 65 units
(all already in `src/`, so no new file was needed), plus Init_overlay.cpp's own two (`850440`, `850460`), each accepted by
key. The units got Camera.h and/or handlingMgr.h where their block needs one. `build.py` matched after each batch, 4c27d4
included, with no `$S` guard row to move.

**Learned:** the initialiser after a block can belong to a file with no block of its own: pedplacement, not BoneNode, owns
`8519b0` (docs/symptoms/2026-11-09-0449-a-header-block-is-inside-its-files-bss.md). The surest owner is a vtable or other
`.rdata` right after the block's constants, then elimination between neighbours that already have their block. Within a
folder, files link in ASCII order, capitals first (docs/symptoms/2026-11-09-0449-link-order-within-a-folder-is-ascii.md),
which names the file between two placed neighbours. Init_overlay's two extra initialisers are distances PC names where
Android's `CCamera::Init` has literals; nothing reads the two results.

**Next:** the twelve blocks left need either a unit PC doesn't have (Android's PedRoutes, TaskCounter, pager, lightning and
VU's PlantSurfPropMgr), a chunk someone holds (TaskCollisionResponse, TaskJumpFall), a name (Sprite's stencil-shadow file),
or a tiebreak (`855550`/`855570` are worldscan and zonecull, or zonecull and ClumpLoad; one of `854fd0`/`854ff0` is
mblur's; `850dd0` has no file between Ped and PedAttractor).
