# VC6 count windows wrap mod 64 too, so measure a RenderWare home by a pad sweep at the home header with the move applied

Family: tools

**Symptom:** a RenderWare declaration copy (#4061) can't go to its home header, because the home is ahead of a VC6
count-fragile function's keys and the move takes it out of its room. On #4099's tree, the rooms were bamatrix
`_rwMatrixOpen` 7f16c0 -31..+2, baclump `RpClumpClone` 749f70 -22..+1 and batextur `_rwTextureOpen` 7f3ea0 -22..+8
([11-24-1647 (RW homes)](2026-11-24-1647-the-rw-sdks-public-headers-name-its-per-module-headers-in-their-automatically-derived-from-lines-so-a-renderware-declaration-copy-goes-home-to-one-named-that-way.md)).
cwpredict's model doesn't cover VC6, and these moves are split: a prototype gives its function a number early, so the
keys ahead of the definition and the keys after it move by different amounts. So a price worked out from counts is
wrong here.

**Try:** measure the window at the home itself, with the move in place. rwm (#4103) put N `extern int` declarations
at the home header's place in the unit, for N = 0..63, and ran try-func each time (`~/.cache/gtasa-pc/fm/rwm/sweep.py`,
outputs in `sw/`). The windows wrap mod 64 as cl 13's do:

| unit (fragile function) | N that keeps, before | with the move |
|---|---|---|
| bamatrix.c (`_rwMatrixOpen` 7f16c0) | 0..2, 28..63 | 16..52 |
| baclump.c (`RpClumpClone` 749f70) | 0..1, 42..63 | 14..37 (both of its moves) |
| batextur.c (`_rwTextureOpen` 7f3ea0) | 0..8, 42..63 | 28..59 |

With the move applied, 0 no longer keeps, so the move needs a payment that lands N inside the new window. Each one
was paid with Android's own include list or a declaration's place. bamatrix.c includes Android's bavector.h, and
baclump.c gets bageomet.h and p2core.h at their places in Android's baclump.cpp list. batextur.c declares its two
static callbacks right before `_rwTextureOpen`, their first user. That removed all three RW #4061 tags, with the same
bytes. The rooms after were bamatrix -16..+20, baclump -10..+13 and batextur -9..+3 (cwprobe `--full`). A payment can
stop fitting when main moves. baclump.c also took baresour.h before #4099 in rwm's trials, but #4099's
PipelineNodeDestroy in p2core.h added 3 symbols, so one of the three had to go. rwm measured each one dropped: without
p2core.h -18..+5, without baresour.h -10..+13, without bageomet.h -8..+15. The unit doesn't use baresour.h, so that one
went. aud53 (#4107) checked that main's baclump.c never had baresour.h: the old comment listed it among the headers the
tree didn't have yet, which went stale when #4094 added it. With it at Android's place, after bamemory.h, RpClumpClone
(749f70) differs.

Before calling a RenderWare home blocked, sweep it. Moving `<string.h>` to Android's place had no effect in batextur.c
or baclump.c. The lead left was bamatrix.h's `_rwMatrixSetOptimizations`, which rwplcore.h's macro names and Android's
bamatrix.h declares. It is +2 and fitted before #4099. rwh landed it in #4105 with its other moves
([11-24-2252 (platform header)](2026-11-24-2252-a-renderware-struct-whose-dwarf-body-is-in-libgtasas-platform-header-goes-to-pcs-d3d9-twin-included-right-after-its-typedef-and-a-decl-file-in-a-cpp-sends-a-type-back-into-its-c.md)), and the rooms after are bamatrix -18..+17 and baclump -9..+14.

batextur.c's prototypes by their first user aren't tagged. aud53 checked that no binary could show where they went,
so their place is a plain declaration order
([11-24-2256 (prototype)](2026-11-24-2256-a-forward-declaration-of-a-static-just-before-its-first-user-is-a-plain-declaration-order-when-libgtasa-defines-the-static-above-its-user-and-android-declares-every-static-in-its-header.md)).
