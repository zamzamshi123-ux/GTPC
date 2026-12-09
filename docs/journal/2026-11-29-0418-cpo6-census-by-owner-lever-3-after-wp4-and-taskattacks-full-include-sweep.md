# 2026-11-29: #3751 (cpo6) census by owner, wp6's lever 3 after wp4, and TaskAttack's full include sweep

**Asked (maintainer):** for the final build from sources and the original tools only (LINK 7.0, no emulation):
(1) a census of main by cause and owner with LINK 7 image bytes; (2) wp6's lever 3 (a maths-only precompiled header for
IplStore, Collision and AnimBlendNode) measured again after wp4's #4354, numbers only, for a ruling; (3) the small
backed rows outside the claimed files (TaskAttack's include sweep, Collision's and IplStore's leftovers, pickups, Heli,
script7, Stats, script10, phones, taskallocator).

Nothing in src/ changed. This entry is docs only. On #3751: the census
[7250367533](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7250367533) and lever 3
[7250486139](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7250486139).

## Done

### Census, main 57c29bc18

- The build `matches`, and so does the ld relink after the LINK 7 link.
- seq2 gives **200 copies** out of order in 66 objects and **9 own functions** in 4: replay 5, StencilShadows 2,
  TaskAnims 1, Timer 1.
- The LINK 7 image differs from the original by **63,687** bytes (**62,150** patched).
- `.text` is 98.74% in place (817 of 883 objects at the original's address). `.rdata` is 99.68%: Radar's 8665c0 is
  the only object off. `.bss` is the same in every object.
- These agree with zsrv's cen11 on the same commit.

By owner. The bytes are imgattr's `.text` bytes per object, with `REF=build/gta_sa.exe`:

| owner | copies | own | ≈ bytes |
|-|-|-|-|
| rpl: replay | 5 | 5 | 10,027 |
| fea: Frontend, script12 | 8 | 0 | 6,083 |
| spr: Sprite | 1 | 0 | 5,271 |
| lst (zsrv): streaming, script11, gamelogic, Vehicle | 46 | 0 | 1,149 |
| ruling: lever 3's units (AnimBlendNode, IplStore, Collision) | 8 | 0 | 2,334 |
| ruling: stub names (script, AnimManager, phones, TimeCycle) | 30 | 0 | 1,499 |
| ruling or `.pch` leads: AEAmbienceTrackManager, 2dEffect, Events, QuadTree, Radar, Camera | 20 | 0 | 3,974 |
| shown blocked: pathfind, TaskAnims, Bmx, cover, StencilShadows, handy, Game, watercannon, AEWMADecoder, Timer, carctrl | 22 | 4 | 18,877 |
| unclaimed (55 objects, none over 900 B) | 60 | 0 | 7,703 |
| outside `.text` contributions | | | 6,206 |

The per-cause table is in the census comment.

Since cpo5's census on 976d19b1c:
- copies 230 → 200;
- image 88,842 → 63,687;
- streaming 19,885 → 836 bytes (#4356);
- MemoryMgr ≈3,000 → 61 (#4353);
- the SecuROM pass's refusals 36 → 29 functions. Their bytes now fall mostly in the refusing unit's own shifted run:
  replay 1,079, pathfind 826.

### Lever 3, measured again

The method is wp6's `third.py` in a `git archive` copy of main, with the `m_mvv2` text (Maths.h, Vector.h, Vector2D.h,
matrix.h) and a full measure.

| | copies | own | image | patched | `.bss` |
|-|-|-|-|-|-|
| main 57c29bc18 | 200 | 9 | 63,687 | 62,150 | |
| + maths header for the 3 | 196 | 9 | 63,257 | 61,720 | same |

That's **-4 copies and -430 bytes** (wp6 measured -571 before #4354).
- AnimBlendNode goes 1 → 0 (InitSlerp).
- IplStore goes 4 → 2: Min, CVector() and CVector2D come in, CPlaceable::GetPosition goes out, and
  CSimpleTransform::GetTranslate stays out.
- Collision goes 3 → 2 (GetMatrix).
- The build matches, and so does the ld relink.
- Only the three units' objects differ from main's: sections other than `.debug*`, and symbol names, compared over every
  object. So the count rooms cost 0.

### Small rows: nothing backed

- **TaskAttack:** I swept every single move of all 58 include lines (3,306 variants, with wp4's fixed trypar.py) for
  CBoundingBox::SetBoundOffset (ColModel.h, 61c1a0).
  - Only one variant places it: AudioEngine.h at the top. That variant changes the unit's `.bss` order, and nothing in
    the original's copy run backs it.
  - WeaponInfo.h (the copies the original has just ahead of SetBoundOffset) added at every place: at the top it places
    SetBoundOffset, but CVector::Magnitude2DSqr goes out. Everywhere else nothing changes.
  - So there's no single-line form.
- **Heli, script7, Stats and pickups:** in each, an own-header copy sits on the wrong side of a precompiled header's
  copy:
  - Heli's SetMatrixForOrientation sits against weather.h's IsSandStorm;
  - script7's SetUsesCollisionRecords against CutsceneMgr.h and Streaming.h;
  - Stats' NumMenusInUse between tag.h's and stuntjump.h's copies;
  - pickups' WeaponGroupSharesAmmo against CutsceneMgr.h.

  That's what the `.pch` holds, not include order, and wp4 had already swept every single move in these units.
- **Collision's CColLine() and operator/, and IplStore's GetTranslate:** they stay out even under lever 3.
- **phones:** the AnimBlendAssociation copies follow nullsub_234, which is the stub-names ruling.
- **taskallocator:** wp4's PedGroup.h move (one copy fewer, +13 image bytes) is the only lever.

## Next

- Lever 3 needs the user's ruling: a third precompiled header, a per-unit list like #4346's.
- The rest of the unclaimed 7.7 KB is spread over 55 objects, and most of it is `.pch` content (pch/x-hdr rows). It
  takes `.pch`-level rulings, not include lines.

Kit: ~/.cache/gtasa-maintainer/cpo6/ (cpo5's kit, and also own6.py by owner, objsame.py, s2d.py, ctxs.py, and trypar.py
with `--tops N`).
