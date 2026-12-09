# 2026-11-27: doc60, round 8: colouring by name, VC6's address temporaries, C2 pool corrections, class K's limits, held functions, and a merge isn't a ruling

**Done.** Docs for round 8's passes after doc59
([its entry](2026-11-26-1819-doc59-round-7-payments-both-ways-the-offset-gap-per-key-shifts-the-census-floor-and-magnitudes-hold.md)),
from cmt (#4209) to hlb (#4219). There are eleven symptom files and this entry, and one earlier file got an update
note. Round 8's brief was to re-audit every "proved blocked" proof against the current models and to find the
original's holds (zsrv's scratch `fm/round8-common.md`).

| PR | Pass | Issues | Outcome | Audit |
|---|---|---|---|---|
| #4209 (merged) | cmt | #3750, #3039 | gamelogic.cpp's comment gives the offset gap (GetHeading's IL at 0x74b against CMaths::ATan2's .pch 0x2b3f, 9204 bytes short); D3D9CUBEFORMATSET's comment records round 4's Q2 acceptance. Comment-only | none |
| #4210 (merged) | rgc | **closes #2726** | D3D9RasterClearGeneric's three depth tests read the global, and the volatile goes. #2892 stays blocked | aud89: PASS. All three tests needed, readable, the weakest of the precedents |
| #4211 (merged) | h0 | #3750 | 37 to 33: GetSexForSpecialPed after GetSexFromModel with its `return true` written out, and three `if (0)` holds (CheckGrid, both DebugShowRange) on "class K's footing" | aud90: GetSexForSpecialPed OK. The three aren't K as written: tagged in #4217 |
| #4212 (merged) | pfv | #2291 | CameraBuildParallelViewMatrix's tag removed: 14 single pairs and a `dot` local, 80/77 nodes. #3024, #3039, #2864 and #2462 re-audited, blocked | aud91: PASS. `dot`'s half is free (x also matches); libGTASA's operand order matches too |
| #4213 (merged) | c13 | **closes #2101** | DoTrainGenerationAndRemoval's 20-local pad replaced by five `pNode` pointers and four merges. #2104, #2303, #2820, #2672, #2686 re-audited | aud92: PASS. Two other LS-test forms also match (optional) |
| #4214 (merged) | dbg | #2740 | site 2's dead LoopStartOffset store re-classed K (a held register), comment only. #2721, #2739, #2748, #2781, #2881, #2970 checked: no flag | aud92: PASS. 112 of 112 numberings give the lea without it, 6 of 6 the `add` with it |
| #4215 (merged) | hla | #3750 | 33 to 24: WaterLevel in libGTASA's order, carctrl's boat speeds through Magnitude, streaming's RemoveTxd; four more `if (0)` holds, citing #4211 | aud93: the plain parts PASS, with a correction to the census rule (DW_AT_inline). aud90: the four aren't K, tagged in #4217 |
| #4216 (issue) | aud90 | new | FAKEMATCH: the seven `if (0)` emission holds, until the maintainer rules | (is the audit) |
| #4217 (merged) | aud90 | #4216 | tags all seven `// FAKEMATCH (#4216)`, comment-only | (is the audit) |
| #4218 (merged) | cs2 | **closes #2291** | CameraSync's tag removed: the second scale line split in both halves, the pos sum in place through `dot`, at.x at tv392 | aud94 pending |
| #4219 (merged) | hlb | #3750 | 24 to 21: TaskAnims.h's RunAnim children in libGTASA's class order, UseSwatRope's CreateSubTask after ControlSubTask, CanBeDeleted's own switch | aud95 pending |

Passes with no PR: aec (PlayBulletHitCollisionSound's hold: nothing in PC's text explains it, and main's order is the
best ours allows, 1 of 19), sum5 (the day's status on #3750, comment 7200584418), aud89, aud91, aud92, aud93.

**Counts** (`link7.py --compare`, main 8b21ece6a):

- #3750: **21** of 11736 out of place, in 14 of 473 objects. Round 8 began at 37 in 26 (48dac549d): GetSexForSpecialPed
  and the three `if (0)` holds took 4 (#4211), hla 9 (#4215) and hlb 3 (#4219). The seven `if (0)` holds are tagged, so
  7 of the 16 gained depend on #4216's outcome.
- LINK 7's bytes in place: `.text` 89.82% and `.rdata` 89.57%, from 86.68% and 87.99% at doc59's entry. `.rdata`
  objects laid out as the original's: 311 of 333 (309 before #4219). COMDATs from the wrong run 0 of 16173.
- build.py `matches`, sha 23343eaae1b8ec10, on main before and after the docs.
- Issues closed: #2726 (#4210, 00:23Z), #2101 (#4213, 00:43Z) and #2291 (#4218, 01:34Z). #4216 was opened by aud90
  (00:52Z). There are 28 open issues (gh, 01:40Z), down from 30 at doc59's entry.

**Census of the 21** (from the per-object list on 8b21ece6a, with round 8's reclassifications):

| kind | functions | count |
|-|-|-|
| waiting on a precompiled inline (P) | AnimManager, Timer, font, loadingscreen's RenderSplash and StartFading behind it (hlb: P, not H), fxSystem's `~FxSystem_c` (hlb: P) | 6 |
| waiting on Magnitude's late copy or a header inline | AECollision's ReportWaterSplash, StencilShadows' GetStencilShadowDistSq pair | 3 |
| held in the original, no lever | AEWeather's AddAudioEvent (behind UpdateParameters, hlb), TaskAnims' `~CTaskComplexPlayHandSignalAnim` | 2 |
| code-less, nothing backs a body | pathfind's EmptyPathFindFunction, PlayerPed's nullsub_409 | 2 |
| an implicit member's chain | replay's five (`??4CPlayerInfo`, `??4CPlayerPedData`: first users never emitted) | 5 |
| first pass in the original against our model | Wanted's WorkOutPolicePresence | 1 |
| naming artefacts (config) | text.cpp's CKeyArray::Unload, CData::Unload | 2 |

**Learned.** One file per finding in docs/symptoms, all from 2026-11-27-0130:

- [*Colouring by name*](../symptoms/2026-11-27-0130-cl-13-charges-a-read-to-the-variable-it-names-after-copy-propagation-so-reading-a-global-instead-of-its-fresh-local-copy-lowers-the-locals-colour-priority-with-the-same-code.md)
  (rgc, aud89). cl 13's priority is per block, a read is charged to the symbol it names, and copy propagation decides
  that first. Reading the global instead of its fresh copy closed #2726. The older
  [volatile file](../symptoms/2026-11-25-1543-a-volatile-read-at-a-call-can-buy-a-register-permutation-by-taking-a-long-ranges-reference-out-of-a-block-which-lowers-another-ranges-priority.md)
  has an update note.
- [*VC6, per half and mod 4*](../symptoms/2026-11-27-0130-vc6-count-scheduler-nodes-per-half-ahead-of-each-cut-and-an-address-temporarys-number-moves-by-one-per-statement-or-pair-ahead-of-the-vectors-first-read.md)
  (pfv, aud91, cs2). Each construct's node cost, the per-half count, and the address temporaries that move by one per
  statement or pair ahead of the at vector's first read.
- [*C2 pools: early temporaries removed in the import walk*](../symptoms/2026-11-27-0130-cl-13-early-temporaries-removed-in-the-import-walk-move-later-pools-so-a-pointer-local-for-a-repeated-plain-array-index-is-a-readable-numbering-lever.md)
  (c13, aud92), with the `while` against `for` inliner frequencies.
- [*Class K's limits*](../symptoms/2026-11-27-0130-class-k-needs-proof-in-the-functions-own-bytes-or-a-use-only-emitted-artifact-and-emission-order-alone-isnt-that-proof-as-k-is-written.md)
  (dbg, aud90): the ruling's text, the proof kinds, and why emission order isn't one.
- [*A dead store as a held definition*](../symptoms/2026-11-27-0130-a-dead-store-that-keeps-a-value-a-variables-definition-is-told-from-a-numbering-probe-by-sweeping-the-numbering-with-and-without-it.md)
  (dbg, aud92): the numbering sweep that tells it from a probe.
- [*Dead-block literals and const-0 locals*](../symptoms/2026-11-27-0130-cl-13-drops-a-dead-blocks-string-literals-unless-its-flag-is-a-global-and-libgtasas-dwarf-keeps-a-const-0-local-flag-so-look-there-for-a-compiled-out-block.md)
  (dbg).
- [*Held by dead IL*](../symptoms/2026-11-27-0130-a-function-with-no-code-can-be-held-by-its-dead-il-and-libgtasas-code-less-line-ranges-and-dwarf-kept-locals-show-where-the-original-compiled-code-out.md)
  (h0, hla, aud90).
- [*Plain levers before H*](../symptoms/2026-11-27-0130-before-calling-a-function-held-in-the-original-try-plain-forms-that-reach-what-libgtasa-inlined-there-or-a-late-header-helper-and-take-own-inline-from-pcs-cpp-not-dw-at-inline.md)
  (hla, aud93, hlb), with aud93's DW_AT_inline correction.
- [*The first child constructor*](../symptoms/2026-11-27-0130-the-first-child-constructor-a-unit-parses-is-the-first-user-of-the-bases-implicit-destructor-so-the-originals-late-copies-give-the-headers-class-order.md)
  (hlb).
- [*CanBeDeleted's own switch*](../symptoms/2026-11-27-0130-canbedeleteds-switch-is-its-own-not-an-inlined-helpers-and-a-return-true-after-the-switch-gives-the-originals-layout.md)
  (hlb): decompiling.md's 2026-11-07 row (line 4647) is out of date. That row was folded from a file, so this file says
  so, as symptoms/README.md asks, and the row is left for the next fold.
- [*A merge isn't a ruling*](../symptoms/2026-11-27-0130-a-merge-isnt-a-ruling-so-check-the-rulings-text-before-citing-a-merged-pr-as-precedent-for-a-tag-class.md)
  (aud90): #4215 cited #4211's merge for stand-ins that the audit then failed.

**Decided.**
- The user's ruling of 2026-11-26: reading deps/vc7's include headers (the CRT and Platform SDK headers the build compiles
  against) is fine, for example for `clang -E` header-order checks. Compiler source stays off limits: deps/vc6,
  deps/vc10-src, deps/vsnet2002 and any other compiler implementation source.
- MAINTAINER-PENDING (aud90): guessed dead-code stand-ins that hold emission order get FAKEMATCH (#4216) unless the
  maintainer extends class K. They are never landed untagged. Agents check rulings, not merges.
- No tag was added or removed by this pass.

**Next.**
- **The K question (#4216)** for the maintainer: does K cover dead code whose PC proof is the emission order, at least
  where libGTASA's DWARF keeps the compiled-out block's locals (CheckGrid, TxdLoad, Shadows)? A yes makes those tags
  plain notes. A no leaves them tagged, or the bodies go and link7 rises by 7.
- **CameraSync** (cs2, #4218): landed and #2291 closed. aud94's audit is pending. aud91's nit for the parallel builder
  (libGTASA's operand order gives the same bytes) is a comment-level follow-up.
- **hlb's result** (#4219): landed. aud95's audit is pending. Leads: CTaskSimpleRunTimedAnim's children (HandsUp, Chat,
  ...) for the first-child rule; Wanted's WorkOutPolicePresence, which questions R7 (were CPool's template members in the
  original's PCH?) and Magnitude's game-wide hold.
- **EmptyPathFindFunction** (452f90): it sits right before pedpath.cpp's first function (452fa0), so it may be
  pedpath.cpp's. That's a config question for the maintainer, not a pass.
- **The census floor**: 21, of which only new evidence of what the original's text held them with would move the H,
  code-less and replay ones. The P waits have no lever under pcw's gaps. text.cpp's two need the maintainer's rename.
- rgc's lead: read the global directly on other cl 13 register-permutation tags where a fresh local copy colours too
  high.
