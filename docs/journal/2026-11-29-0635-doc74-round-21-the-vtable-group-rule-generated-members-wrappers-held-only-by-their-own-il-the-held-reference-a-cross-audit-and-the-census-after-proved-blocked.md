# 2026-11-29: doc74, round 21: the vtable group rule, generated members, wrappers held only by their own IL, the held reference, a cross-audit, and the census after "proved blocked"

**Done.** Docs for round 21, after doc73's
[round 20](2026-11-29-0225-doc73-round-20-image-anchors-stubs-among-include-lines-the-held-cycle-partner-the-originals-pch-content-rdata-copy-order-margins-and-rv-limits.md)
(#4355). This round is mostly compiler rules from zsrv's research agents, none of which landed code. Five new
symptom files, and one extended (the cycle-partner file, with #4356's landing). The maintainer fleet's entries carry
their PRs in full, so they're cited, not repeated: spr's
[ruling numbers](2026-11-29-0353-spr-sprite-addtrilistindices-the-unit-is-37156-bytes-of-il-short-and-the-empty-pch-with-two-fitted-moves-measured-for-a-ruling.md)
(#4357) and [landing](2026-11-29-0410-spr-sprite-cpp-on-the-empty-pch-with-two-fakematch-moves-4358.md) (#4362), cpo6's
[census and lever 3](2026-11-29-0418-cpo6-census-by-owner-lever-3-after-wp4-and-taskattacks-full-include-sweep.md)
(#4360) and [maths header](2026-11-29-0434-cpo6-maths-the-third-precompiled-header-for-iplstore-collision-and-animblendnode.md)
(#4363), own4's [last four own functions](2026-11-29-0500-own4-the-last-four-own-functions-out-of-place-no-backed-form-three-invented-ones-measured-and-one-cause-for-taskanims-and-pathfind.md)
(#4364), fea's [Frontend](2026-11-29-0545-fea-frontends-held-copies-gettimeinmilliseconds-ahead-of-controllerconfig-h-and-script12s-timer-h-gap.md)
(#4366) and rpl's [replay](2026-11-29-0600-rpl-replays-five-held-functions-placed-by-definition-order-storeplayerinfovariables-is-the-first-user.md)
(#4359). Every merged PR below has the same bytes (build.py `matches`, 23343eaae1b8ec10). Image figures are
`build.py --link-only --link7`'s bytes differing, compact, on each PR's own base.

| # | fleet | by | what | audit |
|-|-|-|-|-|
| #4348 | maintainer | cpo5 | docs: census on 976d19b1c, WP4/5/6, the SecuROM refusals by callee | docs |
| #4350 | maintainer | wp5 | Placeable's destructor, three stubs, LoadMonitor.h: copies 230 → 222, image 88,842 → 87,781 | aud139 ([7250604342](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7250604342)): **sound**; FreeStaticMatrix reverses libGTASA's order without saying so |
| #4352 | maintainer | wp6 | CompressQuaternion/DecompressQuaternion in CompressedFloat.h: copies -2, image -80 | aud139: **sound**, backed; two undisclosed swaps, both toward the original |
| #4353 | maintainer | wp5 | MemoryMgr's CMemoryHeap statics in the unit (FAKEMATCH #4351): image 87,701 → 85,320 | aud139: **sound**, backed order, #4351 right |
| #4354 | maintainer | wp4 | include lines at the original's copy-run places in seven units: copies 217 → 200, image 85,320 → 83,250 | none of ours |
| #4355 | zsrv | doc73 | docs: round 20 | docs |
| #4356 | zsrv | rqb | RequestModel's tagged dead reference (FAKEMATCH #4349): image 83,250 → 63,687 | none of ours |
| #4357 | maintainer | spr | docs: Sprite.obj is 37,156 bytes of IL short; R1a/R1d measured | docs |
| #4359 | maintainer | rpl | replay.cpp's five held functions by definition order: own 9 → 4, image 63,687 → 53,677 | none of ours |
| #4360 | maintainer | cpo6 | docs: census by owner, lever 3 after #4354, TaskAttack's include sweep | docs |
| #4362 | maintainer | spr | Sprite.cpp on the empty `.pch`, two FAKEMATCH moves (#4358): copies 199 → 198, image 53,677 → 48,297 | none of ours |
| #4363 | maintainer | cpo6 | the third, maths-only `.pch` for IplStore, Collision, AnimBlendNode: copies 199 → 195, image -430 | none of ours |
| #4364 | maintainer | own4 | docs: the last four own functions, three invented forms measured | docs |
| #4365 | zsrv | lst | RequestTxd ahead of EmptyStreamingFunction1, script11's stuntjump.h: image -393, census -2 | aud140 ([7251928941](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7251928941)): **sound**, image 47,867 → 47,474 as claimed; FYI #4349's body is stale on the pair |
| #4366 | maintainer | fea | Frontend's held copies (FAKEMATCH #4361, #4262 moved): image 47,867 → 42,551 | none of ours |

#4349, #4351, #4358 and #4361 are issues (the FAKEMATCHes for RequestAnimations, MemoryMgr, Sprite and the Pad.h
lines). #4366 merged at 05:31Z, after the brief's range, and is in the counts. No-PR passes of zsrv's, all on #3750
unless named: cen11 ([7250094814](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7250094814)),
sum13 (#3296 [7250192353](https://github.com/Almamu/gtasa-pc-matching/issues/3296#issuecomment-7250192353)), pth3
([7249561002](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7249561002)), vtx
([7250794051](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7250794051)), aud139 (#3751, above),
imp2 ([7251381778](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7251381778)), stw (#3751
[7251592795](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7251592795)) and pred3
([7251980590](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7251980590), #3751
[7251980812](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7251980812)). pred3 merged vtx's and
imp2's predictors (sim3: 281 functions mispredicted against the original over all 368 units, 318 units exact on ours)
and searched every backed definition order with it: libGTASA's line order is worse than ours in 44 of the 112 units
where it differs, so PC's own order is already the original's. Its one candidate, Camera's
Process_SpecialFixedForSyphon after IsTimeToExitThisDWCineyCamMode (Camera.obj 9 → 8 out in a scratch compile),
breaks Process_DW_BirdyCam's count window (51b850, build.py doesn't match), and all 29 placements that fix the copy
are past it. Nothing landed.

**Counts** (doc74, fresh on main cbb43827c = #4366, 06:10-06:30Z, serial; zsrv's scratch `fm/doc74/m/` and
`fm/doc74/img/`, kit `fm/doc74/kit/meas.sh`, `img.sh`). The figures in brackets are doc73's on 4c3f07902.

- **Build:** build.py `matches` (23343eaae1b8ec10) before the LINK 7 image check and after each of the two.
- **Own functions:** `link7.py --compare` gives **4** of 11747 out of place, in 3 of 473 objects (9 in 4):
  StencilShadows 2 (GetStencilShadowDistSq, GetStencilShadowDistSq2), TaskAnims 1
  (`~CTaskComplexPlayHandSignalAnim`) and Timer 1 (UpdateVariables). Replay's five are in place since #4359. cen6
  also counts specialfx's `_$E33`.
- **seq3:** **168** in 64 of cl's objects (199 in 69), and 28 in four rpworld objects, the name-map artifact.
- **Census** (cen10's cen6.py, the maintainer's metric): **191** copies out of order in 64 objects, 111 runs (217 in
  69). The biggest: streaming 41, AnimManager 14, Camera 11, script 10, entryexits 7, carctrl 6, script10 6. By cause:
  `pch-merge` 55, `fol-stub` 45, `inhdr` 16, `inc` 16, `stub-x` 15, `hold` 8.
- **Bytes in place:**
  - `.text` **0x422e08 of 0x42afd9 (99.24%)** (98.28%), the first off now at 404330 (Physical.obj's section);
  - `.rdata` **0x47b1f of 0x47eda (99.68%)** (the same), the first off still at 8665c0 (Radar.obj);
  - `.data` and every other section 100%.
- **Objects at the original's address:** `.text` **819** of 883 (814), `.rdata` 340 of 341, `.bss` 349 of 349.
- **Strict** (cen7's `strict.sh` steps: the real link, then aud121's strict.py):
  - all objects: **19,781** of 20,759 at the original's address (19,545), **18,576** byte-exact (18,074);
  - cl's objects: **14,887** of 15,865 at address (14,651), **14,203** byte-exact (13,701);
  - 0 suspect, 0 unverified.
- **Other:** COMDATs from another object's run 0 of 16173; **20** of the SecuROM pass's 204 functions off their
  address (38); data-coverage 0x0 of asm/'s 0xc3; "LINK's address minus the original's" changes at **322** places
  (372).
- **LINK 7 image:** **42,158** bytes differing (compact) and **40,612** (patched), from 85,320 and 83,620. The pass
  refuses **14** of the compact exe's functions and **2** of the patched one's (32 and 8). By PR, as each landed:
  #4354 -2,070, #4356 -19,563, #4359 -10,010, #4362 -5,380, #4363 -430, #4365 -393, #4366 -5,316. The command leaves
  LINK's image in `build/gta_sa_original.exe`, so build.py ran again after it, ending `matches`. The compact-over-patched
  gap is 1,546 (1,700).
- **`.pch`:** precompiled.h unchanged since #4332 (/O2 `.pch` b2c29475b9906ef7). Three headers now: precompiled.h,
  precompiled_empty.h (#4346; now 15 units, with Sprite.cpp in and IplStore.cpp and Collision.cpp out) and
  precompiled_maths.h (#4363, 3 units). NO_PCH_UNITS has 16.
- **Issues:** **32 open** (gh, 06:21Z): 25 FAKEMATCH issues (#4358 and #4361 new), #2746, #3296, #3736, #3739,
  #3740, #3741 and #3750. `git grep 'FAKEMATCH (#' -- src` gives 41 lines across 25 issues (36 across 22). Open PRs:
  the maintainer's draft #4308 only.
- **Rooms:** not re-probed here (aud140 and pred3 had runs going). The latest full map is aud140's `cwprobe --full`
  on 227c42f07 (#4365), identical to its parent 87449dc22's; lst's on 57c29bc18 + #4365 was 26/26 at 0, carctrl
  430050 at wp4's -4..+6. fea's #4366 came after both; it ran `count-windows.py --shifts -2:2` on its neighbours.

**Learned.** All 2026-11-29-0628, plus one extended file:

- [*The first function that stores a vtable anchors its group*](../symptoms/2026-11-29-0628-the-first-function-that-stores-a-vtable-anchors-its-group-of-inline-virtuals-in-definition-order-and-each-member-waits-by-its-own-key.md)
  (vtx): the anchor, definition order, out-of-class bodies, waits by each member's key, `??_G`/`??_E`; the predictor
  602 → 113 against the original on 38 units.
- [*A compiler-generated member is written after the declaration holding its first user*](../symptoms/2026-11-29-0628-a-compiler-generated-member-is-written-after-the-declaration-holding-its-first-user-h-is-one-helper-per-unit-and-a-call-to-a-held-inline-holds-its-caller-even-uninlined.md)
  (imp2): G1-G7, `??_H` as one helper per unit, the correction to hld5's exemption, sim2's 1,118 → 810 and 286 exact
  units, and cover's sharper block.
- [*The callers never hold a precompiled wrapper, only its own IL can*](../symptoms/2026-11-29-0628-the-callers-never-hold-a-precompiled-wrapper-only-its-own-il-can-so-no-text-of-pathfind-places-removepathregion-and-no-streaming-h-difference-explains-its-wait.md)
  (pth3, stw): RemovePathRegion, #4216's Shutdown block as its stand-in, H1-H5 refuted, RemoveAnimations' wait
  unit-side, and the s3/s2 options.
- [*cl 13 holds the first precompiled call-cycle partner a function references*](../symptoms/2026-11-29-0217-cl-13-holds-the-first-precompiled-call-cycle-partner-a-function-references-so-a-held-partners-copy-says-which-reference-came-first-and-requestanimations-needs-an-invented-one.md)
  (extended: rqb, lst): `(void)&RequestIpl;` holds as the call does, #4356's numbers, and #4365's pair.
- [*A cross-audit of the other fleet's merged PRs*](../symptoms/2026-11-29-0628-a-cross-audit-of-the-other-fleets-merged-prs-runs-each-squash-against-its-parent-and-reads-a-fitted-order-against-libgtasas-definition-lines.md)
  (aud139): the method, and #4350's order against the DWARF.
- [*When the image census runs out of unclaimed work*](../symptoms/2026-11-29-0628-when-the-image-census-runs-out-of-unclaimed-work-split-it-by-what-would-move-each-byte-and-treat-proved-blocked-as-blocked-only-under-todays-rules.md)
  (cen11, sum13, this round's imgattr): ~1 / ~9 / ~37 KB on 57c29bc18; 15 KB of "blocked" freed by new rules; the
  split on cbb43827c.

**Decided** (the rulings of 2026-11-29):

- **00:19Z** (the user, #3750 [7248035897](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7248035897)):
  rqa's RequestAnimations dead reference accepted as FAKEMATCH, under #4349. Landed as #4356.
- **MemoryMgr** ("Accept as FAKEMATCH", #3751, wp5's 7248278432, as #4351's body quotes it): CMemoryHeap's three
  statics out of class in MemoryMgr.cpp, under #4351. Landed as #4353.
- **Sprite R1a** ("R1a as FAKEMATCH", the user through the maintainer, spr's claim #3751
  [7250486788](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7250486788), 04:09Z): Sprite.cpp on
  the empty `.pch`, with Camera.h ahead of sprite2d.h and CalcHorizonCoors last, under #4358. Landed as #4362. R1d
  wasn't taken.
- **Lever 3** ("Accept, listed with evidence", the user through the maintainer, cpo6's claim #3751
  [7250640756](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7250640756), 04:25Z): the third,
  maths-only precompiled header, a per-unit list like #4346's. Landed as #4363.
- **The Pad.h order** (#4361): fea asked for a ruling on the two IL-chosen Pad.h lines (#3751
  [7251227327](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7251227327) and #4366's body).
  The maintainer merged #4366 with them tagged FAKEMATCH at 05:31Z; no separate ruling comment was found. The
  alternative, Frontend_PC.cpp on the empty `.pch`, wasn't taken.

**Open maintainer questions** (no maintainer comment on #3296 since sum12's
[7243038533](https://github.com/Almamu/gtasa-pc-matching/issues/3296#issuecomment-7243038533), checked 06:21Z):

1. **own4's three invented forms** (#4364): A, `if (0) UseFatHands(NULL);` in TaskAnims' destructor (-3,656 alone);
   S, a dead call to GetStencilShadowDistSq at the top of Init, Shutdown and RenderStencilShadows (-1,491); T, Min
   written out in Timer's UpdateVariables (-627). All three: own 4 → 0, image 48,297 → 42,523 on d958d637b, which is
   #4308's condition of no own function out of place.
2. **stw's s3 and s2** (#3751 [7251592795](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7251592795)):
   s3 makes RemovePathRegion wait in pathfind and removes #4216's Shutdown block (-5,157 on 87449dc22); s2 adds
   TaskAnims' wait (-8,813). Both are invented, and s2 overlaps own4's A.
3. **aud139's grading point:** whether a fitted order that reverses libGTASA's definition lines (#4350's
   FreeStaticMatrix) needs a comment naming them or a tag.
4. **Carried from round 20** (stated there): pchz's `cw_end`, nullsub_212's place, the stub names, Radar.obj's
   `.rdata` block, #3296's q2, q6, C4, the hold-steering leads, Rect.h, aud124's payment question.

**Next.**

- The rulings on own4's A/S/T and stw's s3/s2. If s3 or a real cause lands, #4216's Shutdown block goes with it.
- #4349's body: aud140's FYI (its value paragraph names the old pair and RequestIpl's old address).
- pred3's predictor: ModelInfo's missed base anchor, the in-class virtual destructor rule (`??1` after `??_G` in
  some classes, in definition order in others), count windows inside the search, and a file-attributed IL model so
  include moves can be searched offline.
- cover: what `??_H` user the original parsed ahead of formation.h without changing cover.obj's `.bss`.
- Bmx's FindWheelWidth and BlowUpCar wait with nothing to wait on: no rule yet. Vehicle's GetHeightAboveRoad has a
  placing form (an out-of-class body) that libGTASA contradicts.
- A fresh crX cwprobe `--full` on main once nothing of ours runs try-func.
- Carried: TaskGoTo.cpp:3's repeated ColSphere.h; seq3.py's name map; Camera's implicit constructors; the 1,546
  compact-over-patched bytes.
