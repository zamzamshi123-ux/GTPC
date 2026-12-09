# 2026-11-29: doc73, round 20: image anchors, stubs among include lines, the held cycle partner, the original's .pch content, .rdata as copy order, margins and RV's limits

**Done.** Docs for round 20, after doc72's
[round 19](2026-11-28-1923-doc72-round-19-line-records-exactly-yus-two-halves-the-second-pch-payments-across-windows-a-pch-change-reopening-holds-and-seq3s-rpworld-artifact.md)
(#4342, with its follow-up #4343). This round adds seven symptom files and no edits to older ones. The maintainer
fleet's own entries carry their PRs in full, so they're cited, not repeated: wp1's
[bounds](2026-11-28-1925-wp1-the-precompiled-headers-bounds-no-list-move-and-the-second-pch-built-and-measured-for-a-ruling.md)
(#4341) and [second `.pch`](2026-11-28-2000-wp1-the-second-empty-precompiled-header-for-sixteen-units.md) (#4346),
cpo5's [census and work packages](2026-11-29-0045-cpo5-census-after-the-second-pch-three-work-packages-and-the-securom-pass-refusals-knock-on-bytes.md)
(#4348), wp5's [definition orders](2026-11-29-0015-wp5-holds-by-definition-order-placeable-in-libgtasas-hold-three-stubs-and-loadmonitor-h-at-the-originals-places.md)
(#4350) and [MemoryMgr](2026-11-29-0059-wp5-memorymgr-heap-statics-defined-in-the-unit-as-fakematch-4351.md) (#4353), and
wp6's [CompressedFloat.h and levers](2026-11-29-0140-wp6-the-quaternion-pair-in-compressedfloat-h-and-the-precompiled-headers-levers-measured-for-a-ruling.md)
(#4352). Every merged PR below has the same bytes (build.py `matches`, 23343eaae1b8ec10). Image figures are
`build.py --link-only --link7`'s bytes differing, compact.

| # | fleet | by | what | audit |
|-|-|-|-|-|
| #4337 | maintainer | cpo4 | census by image bytes, three work packages, Init_overlay.cpp's WeaponModelInfo.h: image 137,827 → 127,004 | none of ours |
| #4338 | zsrv | own19 | AnimManager's GetAnimation pair and loadingscreen's NewChunkLoaded in libGTASA's order: own 13 → 10, image -3,956 | aud135 ([7244619573](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7244619573)): **sound**; #4122's order was a reorder.py fit, so reverting it is right |
| #4339 | zsrv | nit2 | comments from the #4333/#4335 audits, `m_nStuck = PED_NOT_STUCK` | aud135: **sound**, sections identical |
| #4340 | zsrv | fmx | #4199's RequestTxd tag as an (RV) note, closing #4199: census -1 | aud135: **sound**, RV applies in substance; not a general lever |
| #4341 | maintainer | wp1 | docs: no precompiled.h list move helps; the second `.pch` built and measured | docs |
| #4342, #4343 | zsrv | doc72 | docs: round 19 and its follow-up | docs |
| #4344 | zsrv | wp3 (the maintainer's wp3 changes, credited) | cheat's Placeable.h, FileLoader_overlay's libGTASA order, ModelInfo's handy.h, Entity's DN-colour inlines: image 123,044 → 114,782 | aud136 ([7245259394](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7245259394)): **sound**, every line copies-only; one comment nit |
| #4345 | zsrv | wp2 (the maintainer's wp2 stub placement, credited) | streaming.cpp's 20 include lines and stubs, script's nullsub_236/237, tag's stub: census 317 → 259, image -563 | aud137 ([7246303836](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7246303836)): **sound**, 58 of the maintainer's 71; the 13 left are three gate-bound places |
| #4346 | maintainer | wp1 | the second, empty `.pch` for 16 units (the user's ruling): copies 317 → 292, own 10 → 9; image 89,953 after #4345 | none of ours; cen10 measured its head ([7245779390](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7245779390)) |
| #4347 | zsrv | rdt | carctrl's record.h, Ped.cpp's three headers: `.rdata` objects 338 → 340 of 341, image 89,953 → 88,842 | aud138 ([7247796447](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7247796447)): **sound**; carctrl 430050 fails 5 of 64 shifts (12 before) |
| #4348 | maintainer | cpo5 | docs: census on 976d19b1c, WP4/5/6, the SecuROM refusals by callee | docs |
| #4350 | maintainer | wp5 | Placeable's destructor in libGTASA's place, three stubs and LoadMonitor.h: copies 230 → 222, image 88,842 → 87,781 | none of ours |
| #4352 | maintainer | wp6 | CompressQuaternion/DecompressQuaternion in CompressedFloat.h: copies -2, image 87,781 → 87,701 (after #4350) | none of ours |
| #4353 | maintainer | wp5 | MemoryMgr's CMemoryHeap statics in the unit, FAKEMATCH #4351: copies 220 → 217, image 87,701 → 85,320, refusals 44 → 40 | none of ours |

#4349 and #4351 are issues (the RequestAnimations and MemoryMgr FAKEMATCHes). No-PR passes of zsrv's, all on #3750
unless named: rch ([7243859666](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7243859666),
nothing newly fixable after #4332), cen10 (the image census, above), anc
([7247300784](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7247300784), anchors E-G), pcb
([7247327038](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7247327038), B-D), rqa
([7247526600](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7247526600), A) and pchz (#3751
[7249101494](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7249101494), full builds of
precompiled.h's content levers). rqb (claim
[7247626731](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7247626731), issue #4349) is landing
rqa's form, and pth3 (claim [7249104618](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7249104618))
is on pathfind's RemovePathRegion. Neither had a result when this was written.

**Counts** (doc73, fresh on main 4c3f07902 = #4353, 02:01-02:09Z, serial; zsrv's scratch `fm/doc73/m/`, kit
`fm/doc73/kit/meas.sh`). The figures in brackets are doc72's on 2ba09667f.

- **Build:** build.py `matches` (23343eaae1b8ec10), before the LINK 7 image check and after it.
- **Own functions:** `link7.py --compare` gives **9** of 11747 out of place, in 4 of 473 objects (10 in 5): replay 5
  (RestorePlayerInfoVariables, RestoreStuffFromMem, FinishPlayback, PlayBackThisFrameInterpolation, FastForwardToTime),
  StencilShadows 2 (GetStencilShadowDistSq, GetStencilShadowDistSq2), Timer 1 (UpdateVariables) and TaskAnims 1
  (`~CTaskComplexPlayHandSignalAnim`). cen6 also counts specialfx's `_$E33`.
- **seq3:** **199** in 69 of cl's objects (258 in 83).
- **Census** (cen10's cen6.py, the maintainer's metric): **217** copies out of order in 69 objects, 129 runs (322 on
  2ba09667f by aud135). The biggest: streaming 42, AnimManager 14, carctrl 11, Camera 11, script 10, IplStore 9,
  entryexits 7. By cause: `pch-merge` 61, `fol-stub` 44, `inc` 22, `stub-x` 16, `inhdr` 16, `own-pch` 15, `hold` 9.
- **Bytes in place:**
  - `.text` **0x418a03 of 0x42afd9 (98.28%)** (97.57%), the first off still at 404190 (IplStore.obj);
  - `.rdata` **0x47b1f of 0x47eda (99.68%)** (0x47af3), the first off now at 8665c0 (Radar.obj);
  - `.data` and every other section 100%.
- **Objects at the original's address:** `.text` **814** of 883 (800), `.rdata` **340** of 341 (337), `.bss` 349 of 349.
- **Strict** (cen7's `strict.sh` steps: the real link, then aud121's strict.py):
  - all objects: **19,545** of 20,759 at the original's address (19,014), **18,074** byte-exact (16,931);
  - cl's objects: **14,651** of 15,865 at address (14,120), **13,701** byte-exact (12,562);
  - 0 suspect, 0 unverified.
- **Other:** COMDATs from another object's run 0 of 16173; **38** of the SecuROM pass's 204 functions off their address
  (40); data-coverage 0x0 of asm/'s 0xc3; "LINK's address minus the original's" changes at **372** places (479).
- **LINK 7 image:** **85,320** bytes differing (compact) and **83,620** (patched), from 123,044 and 121,036. The pass
  refuses 32 of the compact exe's functions and 8 of the patched one's. By PR, as each landed: #4344 -8,262, #4345 -563,
  #4346 -24,266, #4347 -1,111, #4350 -1,061, #4352 -80, #4353 -2,381. wp5 gave #4353's patched figure as 83,700 on its
  base before #4352, and #4352's -80 accounts for the difference. The command leaves LINK's image in
  `build/gta_sa_original.exe`, so build.py ran again after it, ending `matches`.
- **`.pch`:** precompiled.h unchanged since #4332 (/O2 `.pch` 050705fc0f440dfa); #4346 added
  src/Game/precompiled_empty.h for EMPTY_PCH_UNITS.
- **Issues:** **30 open** (gh, 02:07Z): 23 FAKEMATCH issues (#4349 and #4351 new), #2746, #3296, #3736, #3739, #3740,
  #3741 and #3750. `git grep 'FAKEMATCH (#' -- src` gives 36 lines across 22 issues (34 across 21): #4351's are in,
  #4349's land with rqb's PR. Open PRs: the maintainer's draft #4308 and wp4's #4354 (02:28Z, after these counts: copies
  217 → 200, image 85,320 → 83,250 by its title).
- **Rooms:** not re-probed here (crX cwprobe runs try-func, and ours had runs going). The latest are wp6's
  `count-windows.py --shifts -4:4` on 754165572 (carctrl 42f3c0 -4..+4 and 430050 -4..+3, AEPedSpeech -4..+4, PedGroup
  5f8180 -0..+4, EventHandler -4..+4, ControllerConfig 52fe10 -0..+4 with -3 and -1 also differing, Init_overlay -4..+4),
  wp5's StencilShadows -8..+8, and aud138's `cwprobe --full` on 976d19b1c (all 26 at 0, only carctrl 430050's map
  changed by #4347: it fails -18..-17 and +4..+6). #4350, #4352 and #4353 came after it.

**Learned.** One file per finding, all 2026-11-29-0217:

- [*LINK 7 image bytes follow the copy each object's shift starts from*](../symptoms/2026-11-29-0217-link-7-image-bytes-follow-the-copy-each-objects-shift-starts-from-not-the-count-of-copies-so-rank-by-anchor-and-charge-refused-functions-to-the-callee.md)
  (cen10's imgattr.py/sim1.py, cpo5's refusals): one 32-byte copy shifting ~19.7 KB, and the anchor list A-G.
- [*A stub defined between two include lines comes out between those headers' copies*](../symptoms/2026-11-29-0217-a-stub-defined-between-two-include-lines-comes-out-between-those-headers-copies-so-the-originals-run-places-it-and-three-places-are-bound-by-gates-not-evidence.md)
  (wp2, aud137, the maintainer's wp2 and wp5): 58 of 71, and the three places a gate decides.
- [*cl 13 holds the first precompiled call-cycle partner a function references*](../symptoms/2026-11-29-0217-cl-13-holds-the-first-precompiled-call-cycle-partner-a-function-references-so-a-held-partners-copy-says-which-reference-came-first-and-requestanimations-needs-an-invented-one.md)
  (rqa, rqb's #4349): rtx's rule from the held side, the contradiction, and the dead reference.
- [*Copies held in the original by no text of their unit*](../symptoms/2026-11-29-0217-copies-held-in-the-original-by-no-text-of-their-unit-say-the-originals-precompiled-header-held-other-bodies-for-those-units-and-no-single-list-change-reproduces-it.md)
  (anc, pcb, cpo5's `epch` rows; wp6's levers and pchz's builds): evidence for the original's `.pch` content, and why no
  list change reproduces it.
- [*An `.rdata` object off its address is usually copies out of order*](../symptoms/2026-11-29-0217-an-rdata-object-off-its-address-is-usually-copies-out-of-order-as-literals-and-vtables-follow-their-first-users-copy-and-link-7s-rdata-bytes-in-place-hide-a-swap-of-pointers.md)
  (rdt, aud138): three of four fixed by copies-only lines, and what the bytes-in-place figure hides.
- [*A hold fixed by a precompiled offset has a margin in bytes*](../symptoms/2026-11-29-0217-a-hold-fixed-by-a-precompiled-offset-has-a-margin-in-bytes-so-list-each-margin-and-the-precompiled-header-changes-that-would-cross-it-before-measuring-one.md)
  (aud135; wp6, pchz): RenderSplash's 166 bytes and GetAnimation(uint32)'s 1,918, and which list moves cross them.
- [*The RV ruling turns a placement tag into a note only where mobile has no trace*](../symptoms/2026-11-29-0217-the-rv-ruling-turns-a-placement-tag-into-a-note-only-where-mobile-has-no-trace-of-the-function-and-pcs-bytes-reject-every-precompiled-form.md)
  (fmx, aud135): #4340 and its limits.

**Decided** (the rulings of the day):

- **12:43Z** (maintainer, #3750 [7239428035](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7239428035),
  with own17's #4324): an order fitted to the original's layout and a copies-only include line go in untagged with a
  comment; an invented hold construct is a FAKEMATCH under its own issue (#4323).
- **14:21Z** (maintainer, opening #4331 for gng's Ped.h lines): an include line there only for the IL it gives the unit
  is a FAKEMATCH under its own cleanup issue; copies-only lines stay untagged.
- **~20:15Z** (the user, through the maintainer, #3751
  [7245158432](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7245158432)): the second, empty
  precompiled header is accepted, "listed with evidence", as an extension of the no-PCH exception. It landed as #4346 for
  16 units: Frontend, pchx's 17th, had no evidence left after #4344.
- **00:19Z, 2026-11-29** (the user, #3750 [7248035897](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7248035897)):
  rqa's `if (0) RequestIpl(index, flags);` is accepted as FAKEMATCH, under #4349. wp5's MemoryMgr form was accepted the
  same way (#4351, #4353). FAKEMATCH cleanup issues take both labels, `cleanup` and `ai`.
- **23:47Z** (maintainer, #3751 [7247661938](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7247661938)):
  cpo5's WP4, WP5 and WP6 are for the maintainer's own agents; zsrv's agents take other work or coordinate there.

**Open maintainer questions** (no maintainer comment on #3296 since sum12's
[7243038533](https://github.com/Almamu/gtasa-pc-matching/issues/3296#issuecomment-7243038533), checked 02:07Z):

1. **wp6's lever 3**, a third, maths-only header (Maths.h, Vector.h, Vector2D.h, matrix.h) for IplStore.cpp,
   Collision.cpp and AnimBlendNode.cpp: copies 228 → 224 and image -571 on 754165572, same `.bss`. It needs the user's
   ruling, and wp6 asks for it to be re-measured after wp4's PR.
2. **pchz's `cw_end`** (CutsceneMgr.h and weather.h last in precompiled.h): image -1,263, own 9, `.bss` and every fragile
   function the same, but copies +1, so it fails "copies must not rise". Whether image bytes outrank the census is the
   maintainer's call. Only "both last" was measured.
3. **nullsub_212's place** (aud137's t1): the census says the top of streaming.cpp, bytes in place say after ModelInfo.h.
4. **Stub names** (wp2's list, #3751 [7245242261](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7245242261)):
   six of seven have none; tag's 49cc10 has `CTagManager::CreateTagPipeline()` as a candidate.
5. **Radar.obj's `.rdata` block**, the last `.rdata` object off: a precompiled constant, #4010's knot, so a `.pch` or
   tools/ decision.
6. **#3296's q2** (RequestTxd's form): aud135 asked for it to be answered as accepted, as #4340 landed it.
7. **Carried from sum12:** q6 and Init_overlay's room; C4, the class-end stand-in; the hold-steering leads
   (AEAmbienceTrackManager(), CEffectUserList(): anc found both still steering); Physical.cpp's lines 1-3; B1; a
   `?$S[scope]` key in tools.

**Next.**

- rqb's PR for #4349 and an audit of it, then the image re-measured: rqa's figure is -19,449 on 89,953, and the `.text`
  under it has moved since.
- pth3's outcome on RemovePathRegion (pcb's B: the original holds it outside the P/F/S model).
- The maintainer's wp4's #4354 (include lines in seven units), then lever 3 re-measured for its ruling.
- A fresh crX cwprobe `--full` on main once nothing of ours runs try-func: the last full run is aud138's on 976d19b1c,
  before the maintainer's #4350, #4352 and #4353.
- The 9 own functions have no backed lever (replay's `??4` first user, StencilShadows' stub identity, TaskAnims'
  original-side hold, Timer's `.pch`): leave them unless a new model turns up.
- Carried: TaskGoTo.cpp:3's repeated ColSphere.h; seq3.py's name map (key by name and occurrence); Camera's three
  implicit constructors' +15..+27 symbols; cpo5's unexplained compact-over-patched bytes, now 1,700 (2,904 on
  976d19b1c).
