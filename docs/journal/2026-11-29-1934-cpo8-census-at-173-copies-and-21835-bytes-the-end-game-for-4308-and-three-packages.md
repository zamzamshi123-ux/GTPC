# 2026-11-29: #3751 (cpo8) census at 173 copies and 21,835 bytes, the end-game for #4308, and three packages

**Asked (maintainer):** for #4308's acceptance test (plain `build.py` with LINK 7.0 ends in `matches`):
1. a census of main by cause and owner, with image bytes, showing which rows are proved to have no backed form and which wait on a ruling;
2. the end-game picture: what backed changes can reach, what needs rulings, and what nothing reaches;
3. three next work packages.

The work was read-only; nothing in src/ changed. On #3751:
- the census and end-game: [7261370826](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7261370826);
- the packages: [7261371120](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7261371120).

## Done

### Numbers

I measured on 7e88d8b34 (#4387) with #4388 merged locally. That tree is main 885bdceef's, apart from one journal file.

| | c075065af (before #4387/#4388) | 885bdceef |
|-|-|-|
| build, ld relink | `matches` | `matches` |
| own functions out of place | 0 | 0 |
| copies out of order (seq2) | 175 in 54 objects | **173** in 53 |
| LINK 7 image, compact / patched | 28,609 / 27,063 | **23,258 / 21,835** |
| `.text` in place | 99.48%, 829 objects | **99.59%**, 830 objects |
| other sections | 100% | 100% |
| SecuROM refusals, compact / patched | 13 / 1 | **10 / 0** |
| compact-over-patched gap (gap.py) | | 1,422 (444530, 4652d0, 4650f0, 407dd0) |
| bssdump | | 0 of 473 objects differ |

### Census by owner and state (patched bytes, with pads and data)

| state | copies | bytes |
|-|-|-|
| live, backed: wpi's stubs (script, AnimManager, phones, TimeCycle) | 30 | 1,769 |
| live, backed: ptl's PtrList.h (Entity) | 3 | 409 |
| released (rmw): streaming 41, pathfind 3 | 44 | 1,059 |
| ruling, measured invented forms: Bmx + Vehicle, handy, Game, 2dEffect, AEAmbienceTrackManager | 10 | 6,003 |
| ruling, maths `.pch` content: IplStore, Collision | 3 | 2,265 |
| ruling, pchz: Events, pickups, Heli, World, script6 | 6 | 1,011 |
| ruling, Rect.h: QuadTree | 5 | 841 |
| ruling, pcg's 4th `.pch`: AEStaticChannel_PC, record, cheat, AERadioTrackManager, carai | 8 | 706 |
| no backed form, proved: script12, TaskGoTo, AEDataStream | 8 | 1,633 |
| Camera (the Syphon move is count-blocked; 7 `.pch` rows) | 11 | 1,243 |
| open: `.pch` rows in vh2's headers | 17 | ≈1,330 |
| open: other `.pch` rows (Streaming.h, specialfx.h, CompressedFloat.h, Vector.h) | 12 | ≈730 |
| open: own-header rows (EventHandler 3, MemoryMgr 3, taskallocator 2, ...) | 16 | ≈1,320 |
| COMDATs in a neighbour's run (no copy of their own) | 0 | 1,514 |

The proofs, by row:
- script12 and TaskGoTo: nof, in doc75 (2026-11-29-1051) and doc76 (2026-11-29-1824).
- AEDataStream, AEStaticChannel_PC and Heli: wgv (2026-11-29-1850).
- QuadTree: pcho (2026-11-28-0406).
- Camera's Syphon move: doc74 (2026-11-29-0635).
- AEStaticChannel_PC and Heli have no backed form, but each is reached by a ruling: pcg's `tlate` and pchz.

### End-game

**Backed changes:** realistically 2.5-4.5 KB and 25-45 copies. They are:
- wpi's DWARF stubs;
- ptl;
- vh2's `.pch` reorders;
- Camera with a payment;
- the own-header singles;
- pathfind.h.

The neighbours' runs and the 10 compact refusals go with them. res2's sim5 multi-line include search and pred3's definition-order search found nothing more, so this is a ceiling.

**Rulings:** about 11-12 KB.
- The five measured invented forms: 6,003.
- One `.pch`-list decision. pcg's 4th header measured -1,213 (7 units), -1,664 (114 units) and a ceiling of -2,139 (6 headers). pchz measured -1,263 for +1 copy.
- Rect.h.
- The maths `.pch` content: 2,265.
- The stub names.

**Nothing reaches today:** about 1.5-3 KB.
- TaskGoTo.
- script12's last 2 copies.
- AEDataStream, unless its invented IUnknown() user is measured and accepted.
- Camera's `.pch` rows.
- IplStore's and Collision's remainder.

So the acceptance test can't pass on backed changes alone. It needs the yes/no answers, a `.pch`-list decision, Rect.h, the maths `.pch` content and the stub names. After those, the last ≈2 KB needs either new compiler evidence or FAKEMATCH forms fitted object by object.

## Next

The packages (briefs on #3751):

- **WP-C:** Camera.cpp. The Syphon move in libGTASA's order, with a backed count payment for 51b850. 1-4 copies, ≈150-450 bytes.
- **WP-E:** EventHandler.cpp, PC_GrassRenderer.cpp and TaskAttack.cpp. The own-header singles, by sim5's hold rules and definition order only. 0-5 copies, ≤ 790 bytes.
- **WP-T:** pcg's 4th precompiled header (Timer.h after tag.h), as a **draft** for the ruling. tools/build.py's new list, precompiled_tlate.h and ide/. 7-16 copies, ≈1.2-1.7 KB. Offer it to pcg first.

## Learned

- imgattr2 needs the **real** patched exe as `REF` and LINK's patched output as the image. cpo7's l7copy.sh saves LINK's patched exe as `patched.exe`, so that file is the image, not the reference. Take the reference from build/gta_sa.exe after the ld relink. Otherwise the table is LINK compared with itself (1,567 bytes).
- Once #4387 landed, the patched build has no SecuROM refusal left. The compact build's 10 are all in the script, streaming and QuadTree runs.

Kit: `~/.cache/gtasa-maintainer/cpo8/` holds:
- cpo7's scripts;
- own8.py, the tables by state;
- run1.sh, the whole measurement in one go;
- census.md and packages.md.
