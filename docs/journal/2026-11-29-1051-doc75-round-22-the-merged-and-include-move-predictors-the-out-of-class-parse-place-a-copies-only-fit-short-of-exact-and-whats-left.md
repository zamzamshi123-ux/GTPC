# 2026-11-29: doc75, round 22: the merged and include-move predictors, the out-of-class parse place, a copies-only fit short of exact, and what's left

**Done.** Docs for round 22, after doc74's
[round 21](2026-11-29-0635-doc74-round-21-the-vtable-group-rule-generated-members-wrappers-held-only-by-their-own-il-the-held-reference-a-cross-audit-and-the-census-after-proved-blocked.md)
(#4367). This round zsrv's agents turned the order rules into two predictors and searched with them: pred3 over every
backed definition order (nothing left), pred4 over every single include line (eight copies-only moves, three landed).
nof found what places Bmx's no-form pair. Four new symptom files. pred3's numbers are also in doc74's entry and
[vtx's file](../symptoms/2026-11-29-0628-the-first-function-that-stores-a-vtable-anchors-its-group-of-inline-virtuals-in-definition-order-and-each-member-waits-by-its-own-key.md);
here they're cited, with how to run it. Every merged PR below has the same bytes (build.py `matches`,
23343eaae1b8ec10). Image figures are `build.py --link-only --link7`'s bytes differing, compact, on each PR's own base.

| # | fleet | by | what | audit |
|-|-|-|-|-|
| #4365 | zsrv | lst | RequestTxd ahead of EmptyStreamingFunction1, script11's stuntjump.h after Streaming.h: image 47,867 → 47,474 (-393), census -2 | aud140 ([7251928941](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7251928941)): **sound**; FYI #4349's body is stale on the pair |
| #4368 | zsrv | pred4 | Physical.cpp's matrix.h first (CMatrix::Rotate 541e90 ahead of ColModel.h's 541eb0): seq3 168 → 167, image 42,158 → 42,014 (-144) | none; pred4's own full gates ([7252509386](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7252509386)) |
| #4369 | zsrv | wp4b | carai.cpp's TaskPolice.h and carctrl.cpp's ColModel.h at the original's copy-run places: seq3 167 → 165, image 42,014 → 41,919 (-95) | none; wp4b's own full gates ([7253029182](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7253029182)) |

The maintainer merged all three (05:20Z, 07:36Z, 08:26Z). The maintainer's fleet has opened and merged no PR since
#4366 (05:31Z, in doc74's table); its only open PR is still the draft #4308. No-PR passes of zsrv's, all on #3750
unless named: pred3 ([7251980590](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7251980590),
#3751 [7251980812](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7251980812)), sum14 (#3296
[7252097236](https://github.com/Almamu/gtasa-pc-matching/issues/3296#issuecomment-7252097236)) and nof
([7253436349](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7253436349)).

**Counts** (doc75, fresh on main 57bca4b8d = #4369, 10:43-10:49Z, serial; zsrv's scratch `fm/doc75/m/` and
`fm/doc75/img/`, kit `fm/doc75/kit/meas.sh`, `img.sh`, doc74's with the paths changed). The figures in brackets are
doc74's on cbb43827c.

- **Build:** build.py `matches` (23343eaae1b8ec10) before the LINK 7 image check and after each of the two.
- **Own functions:** `link7.py --compare` gives **4** of 11747 out of place, in 3 of 473 objects (the same):
  StencilShadows 2, TaskAnims 1 and Timer 1, the same four.
- **seq3:** **165** in 63 of cl's objects (168 in 64), and 28 in four rpworld objects, the name-map artifact.
- **Census** (cen10's cen6.py, the maintainer's metric): **188** copies out of order in 63 objects, 109 runs (191 in
  64, 111). The biggest: streaming 41, AnimManager 14, Camera 11, script 10, entryexits 7, script10 6, carctrl 5. By
  cause: `pch-merge` 54, `fol-stub` 45, `inhdr` 16, `stub-x` 15, `inc` 14, `hold` 8. `vt` is 3 rows: Bmx's pair and
  Vehicle's GetHeightAboveRoad.
- **Bytes in place:**
  - `.text` **0x422ec2 of 0x42afd9 (99.24%)** (0x422e08), the first off still at 404330 (Physical.obj's section);
  - `.rdata` 0x47b1f of 0x47eda (99.68%), the same, the first off still at 8665c0 (Radar.obj);
  - `.data` and every other section 100%.
- **Objects at the original's address:** `.text` **820** of 883 (819), `.rdata` 340 of 341, `.bss` 349 of 349.
- **Strict** (cen7's `strict.sh` steps: the real link, then aud121's strict.py):
  - all objects: **19,791** of 20,759 at the original's address (19,781), **18,586** byte-exact (18,576);
  - cl's objects: **14,897** of 15,865 at address (14,887), **14,213** byte-exact (14,203);
  - 0 suspect, 0 unverified.
- **Other:** COMDATs from another object's run 0 of 16173; 20 of the SecuROM pass's 204 functions off their address
  (the same); data-coverage 0x0 of asm/'s 0xc3; "LINK's address minus the original's" changes at **315** places (322).
- **LINK 7 image:** **41,919** bytes differing (compact) and **40,373** (patched), from 42,158 and 40,612: `.text`
  40,564, `.rdata` 1,289, `.data` 66. The SecuROM pass refuses **14** of the compact exe's functions and **2** of the
  patched one's (the same). By PR: #4368 -144, #4369 -95. The command leaves LINK's image in
  `build/gta_sa_original.exe`, so build.py ran again after it, ending `matches`. The compact-over-patched gap is 1,546.
- **`.pch`:** unchanged since doc74: precompiled.h (/O2 `.pch` b2c29475b9906ef7), precompiled_empty.h (15 units),
  precompiled_maths.h (3 units); NO_PCH_UNITS 16.
- **Issues:** **32 open** (gh, 10:42Z), the same 32: 25 FAKEMATCH issues, #2746, #3296, #3736, #3739, #3740, #3741 and
  #3750. `git grep 'FAKEMATCH (#' -- src` gives 41 lines across 25 issues (the same). Open PRs: #4308 only.

**Learned.** All 2026-11-29-1046:

- [*The merged order predictor gets 318 units exact, and its search of every backed definition order finds one gain, which a count window blocks*](../symptoms/2026-11-29-1046-the-merged-order-predictor-gets-318-units-exact-and-its-search-of-every-backed-definition-order-finds-one-gain-which-a-count-window-blocks.md)
  (pred3): sim3.py/lib3.py and how to run them, 281 of 25,781 against the original, the 1,513 candidates, and
  Camera's Syphon move against Process_DW_BirdyCam's window (51b850).
- [*libclang tags each IL body with its include piece*](../symptoms/2026-11-29-1046-libclang-tags-each-il-body-with-its-include-piece-so-the-predictor-searches-include-moves-and-finds-8-copies-only-ones-in-25234.md)
  (pred4): attr.py, incl.py's pieces, val.py's 14 of 17, search4.py and filt.py, the 25,234 → 8, and the free
  include space used up.
- [*An out-of-class body parsed after the vtable anchor is written at its parse place*](../symptoms/2026-11-29-1046-an-out-of-class-body-parsed-after-the-vtable-anchor-is-written-at-its-parse-place-so-a-trivial-virtual-ahead-of-a-waiting-g-was-defined-late-in-the-cpp.md)
  (nof): R1-R3 with the w0/o4 black boxes, Bmx's trial (-2,821), and why it isn't backed.
- [*A copies-only include line can fit short of exact, or cost image bytes through the `.rdata` section order*](../symptoms/2026-11-29-1046-a-copies-only-include-line-can-fit-short-of-exact-or-cost-image-bytes-through-the-rdata-section-order.md)
  (wp4b): carctrl's ColModel.h after player.h (#1328), net -1; taskallocator's PedGroup.h dropped for +13.

One correction to nof's result file: handy's GETANIMHIERARCHYFROMATOMIC is at 734a10 in the original (333a10 is its
section offset) and 734610 in ours.

**Decided.** No new rulings: no maintainer comment on #3296, #3750, #3751, #3736 or #4308 since 05:31Z (checked
10:42Z). The merges of #4368 and #4369 confirm, again, that a copies-only include line goes in untagged with a layout
comment (12:43Z), including one that fits short of exact and says so.

**What's left of the 41,919 bytes** (imgattr on 57bca4b8d, `fm/doc75/img/attr.txt`; doc74's split is in
[the census file](../symptoms/2026-11-29-0628-when-the-image-census-runs-out-of-unclaimed-work-split-it-by-what-would-move-each-byte-and-treat-proved-blocked-as-blocked-only-under-todays-rules.md)):

- **About 13.5 KB of measured invented forms, waiting on a yes or no** (sum14's ranked list on #3296, 7252097236,
  plus nof's Bmx):

  | object | bytes now | form | asked in |
  |-|-|-|-|
  | pathfind | 5,224 | stw's s3: RemovePathRegion written as a call to the later RemoveScript, replacing #4216's Shutdown block (-5,157 on 87449dc22) | #3751 [7251592795](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7251592795) |
  | TaskAnims | 3,425 | own4's A, `if (0) UseFatHands(NULL);` (-3,656), or stw's s2's TaskAnims half; one or the other | #4364, #3750 [7251114937](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7251114937) |
  | Bmx | 2,827 | nof's two out-of-class bodies at the end of Bmx.cpp, untagged or FAKEMATCH (-2,821) | #3750 [7253436349](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7253436349) |
  | StencilShadows | 1,487 | own4's S, a dead call to GetStencilShadowDistSq in three functions (-1,491) | #4364 |
  | Timer | 540 | own4's T, Min written out in UpdateVariables (-627) | #4364 |

  That's 13,503 bytes of the objects, and with A, S and T own 4 → 0. The Bmx answer also covers Vehicle's
  GetHeightAboveRoad (222). sum14's smaller items (pchz's CutsceneMgr.h/weather.h -1,263 for +1 copy; 2dEffect 726 and
  AEAmbienceTrackManager 488 by hold-steering) are the same kind of question.
- **About 8 KB with no form at all** (7,919 bytes, nof's list by mechanism, today's bytes):
  - a `.pch` offset-gap hold on the original's side: script12 926 (CCamera's IsCamTrackScriptRunning and
    IsCamMoveScriptRunning, 474870/4748a0, reach the precompiled CTimer::GetTimeInMilliseconds);
  - ours holds or places early, the original's copy is earlier: cover 2,013 (CPointList(), a P gap plus `??_H`),
    carctrl 1,251 (now CPlayerInfo::GetLastTargetVehicle, kept out by #1328's player.h first, and CDebug::DebugLog's
    header order), Game 843 (std::allocator's template instantiation place), watercannon 762 (a P gap plus a generated
    constructor), AEWMADecoder 669 (`??_E`, imp2's G rules) and TaskGoTo 517 (CPathNode::GetCoors, merge order);
  - a header inline's parse place: handy 938 (GETANIMHIERARCHYFROMATOMIC; moving it puts an inline outside its header,
    which stays tagged under 2026-11-24).
- The rest are open rulings with a ceiling (doc74's list), landed units' remainders (IplStore 1,547, Radar 758) and
  146 small objects.

**Open maintainer questions** (sum14's B and C on #3296, 7252097236): the table above; pchz's bytes-or-copies
question; the stub and nullsub names; streaming's nullsub_212 place; Rect.h; C4; aud124's payment; q6; aud139's
grading point on #4350.

**Next.**

- The rulings above. If s3 lands, #4216's Shutdown block goes with it; take s2 or A for TaskAnims, not both.
- If the Bmx form is accepted, land it with the full gate set nof didn't run (try-func `--all`, `--nonmatching`,
  check-relocation, cwprobe `--full`, pairreg, objcmp, bssdump), and Vehicle's GetHeightAboveRoad with it.
- pred3's predictor: count windows inside the search (a move across a fragile function's key is a payment);
  ModelInfo's missed base anchor; the in-class virtual destructor rule.
- pred4's: the 196 IL-gap candidates as FAKEMATCH material only if a ruling asks for them; a check of the
  predictor's three over-predictions (carai, PedIntelligence, script).
- The no-form 8 KB needs new compiler evidence, object by object: cover's `??_H` user, script12's P gap, Game's
  template place.
- Carried: #4349's stale body (aud140's FYI); a fresh crX cwprobe `--full` on main; TaskGoTo.cpp:3's repeated
  ColSphere.h; seq3.py's name map; Camera's implicit constructors; the 1,546 compact-over-patched bytes.
