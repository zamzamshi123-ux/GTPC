# 2026-12-02: precompiled_anim.h without Draw.h and matrix.h; AnimManager.cpp's IL-only AtomicModelInfo.h line goes (#4435)

**Done:** FAKEMATCH #4435 is retired by a `.pch` list. AnimManager.cpp no longer reads AtomicModelInfo.h first for its IL. Its includes are now Android's (AnimManager.cpp:1-15), plus the BaseModelInfo.h line it already had. `precompiled_anim.h` (the ninth header, used by AnimManager.cpp alone) loses Draw.h and matrix.h.

**Evidence: the copy run's order.** The original's AnimManager.obj starts with ten `.pch` copies (4d3780-4d38b0):
- CAnimBlendAssocGroup's three;
- AddListLink and CQuaternion::Invert;
- CAnimBlendHierarchy's setters and link pointers;
- CAnimBlendStaticAssociation::SetFlag;
- CAnimBlendAssociation's SetFlags and GetList;
- CAnimBlock's two.

Only then come the unit's own functions, starting with AnimManagerReturnZero (4d38d0).

A precompiled inline's copy comes out where the unit's own IL passes the inline's offset in the `.pch` (docs/symptoms/2026-11-25-1428-*). Without the AtomicModelInfo.h line, under the old list, AnimManagerReturnZero (U 30067) comes ahead of the last five records (CAnimBlendAssociation's and CAnimBlock's, P ~32000-33500): 6 copies out, 0 own out (rt2b measured the same).

Draw.h and matrix.h sat ahead of the animation headers in the list. Taking them out has two effects:
- every record after them sits lower;
- the unit reads the two headers itself, which adds unit IL ahead of AnimManagerReturnZero.

In one-unit compiles, matrix.h alone gives 2 out, and with Draw.h too, 0. A first-improvement climb over drops and moves of the list's headers stopped there. Draw.h and matrix.h don't reach Camera.h or handlingMgr.h, so the unit's `_$E` initialisers are unchanged (rule E1).

The list is a measured fit (one-unit compiles of real cl 13), not a known original list.

**Gates** (`.wt/incA`, serial; main = 86f655aaa's gate run, this = the branch on 1b54afb45 (#4802 merged, same bytes)):

| | main | this |
|-|-|-|
| build | `matches` 23343eaae1b8ec10 | `matches`, twice (normal exe too) |
| copies out of order (seq2/cen6) | 7 in 3 objects | 7 in 3 objects |
| own functions out of place | 0 of 473 | 0 of 473 |
| adjacent original pairs (pairreg) | | fixed 0, regressed 0 |
| `.text` in place (LINK 7) | 0x42af41 | 0x42af41 |
| LINK 7 image (`--link-only --link7`) | 206 bytes differ | 206 |
| strict | 20,215 exact, 0 SUSPECT | 20,215 exact, 0 SUSPECT |
| count-fragile rooms (cwprobe --full) | all -9..+14 | all -9..+14 |

Also: try-func --all 0 failed; `--nonmatching` builds; check-relocation and data-coverage (0x0 of 0xc3) as main's; no non-`.text` symbol moved (12,875); `.bss` 0 of 1,036 objects differ (bssdump). AnimManager.obj: all 105 functions are byte-identical with cl's label numbers normalised, every other section is identical, and only the COMDAT order and label numbers differ. objcmp (against #4809's objects) shows no other change but Stats.obj, which is #4809's own, and the three RenderWare objects whose timestamps differ in every build. cwprobe --full: all -9..+14 at 0, every room as main's. `count-windows.py --shifts -2:2 --check` passes, so `config/count-windows.csv` is unchanged. `gen-ide.py --check` passes.
