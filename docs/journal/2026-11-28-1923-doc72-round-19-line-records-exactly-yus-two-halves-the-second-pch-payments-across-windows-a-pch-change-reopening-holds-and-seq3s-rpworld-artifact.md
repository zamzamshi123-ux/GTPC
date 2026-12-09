# 2026-11-28: doc72, round 19: line records exactly, /Yu's two halves, the second .pch, payments across windows, a .pch change reopening holds, and seq3's rpworld artifact

**Done.** Docs for round 19, after doc71's
[round 18](2026-11-28-1548-doc71-round-18-copies-only-lines-ruled-one-copy-shifting-155-line-records-the-three-pch-files-guard-renames-and-gap-payments.md)
and the maintainer fleet's [cpo4 census](2026-11-28-1800-cpo4-census-by-image-bytes-three-work-packages-and-init-overlays-weaponmodelinfo-h.md).
This round extends doc71's line-record file with lnr's results, adds six symptom files, and adds a note to doc71's
journal (its "+28 in rpworld"). Every merged PR below has the same bytes (build.py `matches`, 23343eaae1b8ec10).
Copy counts are seq3 unless a row says seq2, the measure of the maintainer's fleet and of cen6's census.

| # | by | what | audit |
|-|-|-|-|
| #4334 | doc71 | docs: round 18 | docs |
| #4335 | pgw | CPedStuckChecker's constructor in PedIntelligence.cpp with TaskGoTo.h after TaskSecondary.h, and PedGroup.cpp's TaskAnims.h, paid with libGTASA's DWARF declarations: seq3 268 → 263, `.text` in place 0x40d097 → 0x40d475 | aud134 ([7242983673](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7242983673)): **sound**, one stale comment (#4336), three nits (#4339) |
| #4336 | aud134 | PedIntelligence.cpp's include-order comment after #4335 | comment only |
| #4337 | cpo4 (the maintainer's) | census by LINK 7 image bytes, three work packages, Init_overlay.cpp's WeaponModelInfo.h at the original's place: seq2 324 → 323, image 137,827 → 127,004 | none of ours |
| #4338 | own19 | AnimManager.cpp's GetAnimation pair and loadingscreen.cpp's NewChunkLoaded in libGTASA's order: own 13 → 10, seq3 263 → 259, image -3,956 | aud135 claimed it ([7243719270](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7243719270)); no verdict when this was written |
| #4339 | nit2 | comments from the #4333 and #4335 audits, and CPedStuckChecker's `m_nStuck = PED_NOT_STUCK` (Android's :81) | aud135 (same claim); nit2's objcmp: 0 sections differ |
| #4340 | fmx | #4199's RequestTxd body as an (RV) note, at the original's place ahead of EmptyStreamingFunction1, closing #4199: census 324 → 323 | none yet |
| #4341 | wp1 (the maintainer's) | docs: WP1, no precompiled.h list move helps, and the second `.pch` built as a real mechanism and measured for a ruling ([journal](2026-11-28-1925-wp1-the-precompiled-headers-bounds-no-list-move-and-the-second-pch-built-and-measured-for-a-ruling.md)) | docs |

#4338 and #4339 merged within 7 seconds of each other (18:20Z), and #4340 at 18:51Z. The counts below are on the
result. #4341 (docs only, 19:26Z) came after them.

No-PR passes:

- **lnr** (#3751 [7241884771](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7241884771)): the
  line-record rule, and libGTASA's line numbers flip no hold.
- **aud133** (#3750 [7241945880](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7241945880)):
  #4333 **passes** on top of #4332's `.pch` (seq3 271 → 268, the same -3). Its one nit went into #4339.
- **pchx** (#3751 [7242662775](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7242662775)) and
  **pchy** ([7243282030](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7243282030)): the
  `.pch` research and the second `.pch` priced.
- **cen9** (#3750 [7242828193](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7242828193)): the
  census on e6ddd3028, the rooms after #4335, and the leads own19 and rch took.
- **sum12** (#3296 [7243038533](https://github.com/Almamu/gtasa-pc-matching/issues/3296#issuecomment-7243038533)):
  the addendum to sum11.
- **rch** (#3750 [7243859666](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7243859666)):
  nothing newly fixable after #4332 beyond own19's two.

**Counts** (doc72, fresh on main 2ba09667f = #4340, 18:58-19:04Z, serial; zsrv's scratch `fm/doc72/m/`, and
`fm/doc72/m-5e7022f14/` for the main before #4340). The figures in brackets are doc71's on 694d8103f.

- **Build:** build.py `matches` (23343eaae1b8ec10), before and after the LINK 7 image check.
- **Own functions:** `link7.py --compare` gives **10** of 11747 out of place, in 5 of 473 objects (13 in 7): replay 5,
  StencilShadows 2, Timer 1, font 1 and TaskAnims 1, as own19 left them.
- **seq3:** **258** in 83 of cl's objects (268 in 86). The biggest are streaming 37, carctrl 17, IplStore 11,
  AnimManager 11, script 10, replay 10 and Camera 9. The 28 that seq3 lists in four rpworld objects aren't moves
  ([the seq3 file](../symptoms/2026-11-28-1901-seq3s-28-in-four-rpworld-objects-are-repeated-asm-labels-colliding-in-its-name-map-not-copies-out-of-order.md)).
  #4340 left seq3 where it was (258 on 5e7022f14 too).
- **Bytes in place:**
  - `.text` **0x41109f of 0x42afd9 (97.57%)** (97.19%), the first off still at 404190 (IplStore.obj);
  - `.rdata` **0x47af3 of 0x47eda (99.66%)** (0x47aee), the first off still at 858b10 (AEWeaponAudioEntity.obj);
  - `.data` 100%.
- **Objects at the original's address:** `.text` **800** of 883 (797), `.rdata` **337** of 341 (336), `.bss` 349 of 349.
- **Strict** (cen7's `strict.sh` steps: a rebuild and the real link, then aud121's strict.py):
  - all objects: **19,014** of 20,759 at the original's address (18,897), **16,931** byte-exact (16,779);
  - of the 2,083 at their address that differ, 1,562 differ only in pointers to the same symbol, and 521 are library
    functions with no functions.csv size;
  - cl's objects: 14,120 of 15,865 at address (14,003), 12,562 byte-exact (12,410);
  - 0 suspect, 0 unverified.
- **Other:** COMDATs from another object's run 0 of 16173; 40 of the SecuROM pass's 204 functions off their address
  (40); data-coverage 0x0 of asm/'s 0xc3 data bytes; "LINK's address minus the original's" changes at **479** places
  (500).
- **LINK 7 image:** `build.py --link-only --link7` gives **123,044** bytes differing (compact) and **121,036**
  (patched), from 139,178 and 137,170. By PR: #4335 1,351 (doc71's 139,178 → cen9's 137,827; #4334 is docs), #4337
  10,823 (cpo4) and #4338 3,956 (own19). doc72's run on 5e7022f14 gave 123,045, and wp1's 123,044, so #4340 changed
  nothing measurable. The SecuROM pass can't rewrite 39 of the
  compact exe's 204 functions and 8 of the patched one's 10. The command leaves LINK's image in
  `build/gta_sa_original.exe`, so build.py ran again after it, ending `matches`.
- **`.pch`:** no change to precompiled.h since #4332. The /O2 `.pch` is still 050705fc0f440dfa.
- **Issues:** **28 open** (gh, 18:57Z): 21 FAKEMATCH issues (#4199 closed with #4340) and #2746, #3296, #3736, #3739,
  #3740, #3741 and #3750. `git grep 'FAKEMATCH (#' -- src` gives 34 lines across 21 issues (35 across 22). The only
  open PR is the maintainer's draft #4308 (19:24Z).
- **Rooms:** not re-probed here: crX cwprobe runs try-func, and ours were running theirs. The last full map is cen9's
  on e6ddd3028 (`fm/cen9-rooms.txt`): gangwars -3..+32, ControllerConfig -0..+12, PedGroup -0..+5, Camera -6..+6,
  train -31..+11, Init_overlay -31..+1, Stats -4..+4, carctrl -31..+5, EventHandler -30..+24, TaskPolice -24..+32,
  TaskAttack -31..+21, AEPedSpeech -17..+32 and AEPoliceScanner -11..+0. Since then #4337 gave Init_overlay -25..+31
  by cpo4's `count-windows.py`, and #4338, #4339 and #4340 each kept all 26 maps the same.

**Learned.** One file per finding, all 2026-11-28-1901 but the first:

- [*An IL line record takes one byte of line below line 128 and three from 128 on*](../symptoms/2026-11-28-1540-an-il-line-record-takes-one-byte-of-line-below-line-128-and-three-from-128-on-so-a-pch-gap-hold-depends-on-the-files-line-numbers-not-only-its-order.md),
  **extended** (lnr): `4f 01 <line>`, 3 or 5 bytes with no further step, blank lines and comments free, a record for
  every line with a token. libGTASA's line numbers move keys by a median of 230 bytes against gaps of 5-18 KB, flip no
  hold, and make Placeable worse.
- [*Under /Yu a unit's function order depends only on what the .pch holds*](../symptoms/2026-11-28-1901-under-yu-a-units-function-order-depends-only-on-what-the-pch-holds-and-yu-itself-decides-the-bss-so-adding-units-to-no-pch-units-loses-their-bss.md)
  (pchx): no `/Yu` and an empty `/Yu` give the same order in all 366 units, `/Yu` decides the `.bss`, so extending
  NO_PCH_UNITS loses every candidate's `.bss`.
- [*A second, maths-free .pch for 17 units*](../symptoms/2026-11-28-1901-a-second-maths-free-pch-for-17-units-measured-in-process-with-a-control-gains-24-copies-and-24-kb-of-image-and-is-the-maintainers-build-decision.md)
  (pchx, pchy, and wp1's #4341): options A-D with copies, own, image and strict, l7swap.py's in-process measure with
  its control, the real mechanism agreeing, and why it's the maintainer's call.
- [*A payment of real declarations is paid in every window the header reaches*](../symptoms/2026-11-28-1901-a-payment-of-real-declarations-is-paid-in-every-window-the-header-reaches-so-it-moves-other-units-rooms-and-can-block-later-payments.md)
  (pgw, aud134, #4335): seven rooms moved, Init_overlay's +1 and what it blocked, q6, and #4337 reopening the room.
- [*A precompiled-header change reopens the holds it moves*](../symptoms/2026-11-28-1901-a-precompiled-header-change-reopens-the-holds-it-moves-so-re-read-the-units-whose-gaps-it-crossed-and-their-backed-orders.md)
  (cen9, own19, rch): #4332's 3.99 KB, AnimManager's reverted #4122 order, NewChunkLoaded's 166-byte margin, rch's
  re-check, and the copies left coming too early.
- [*An include line is copies-only when the original's run has that header's own copies there*](../symptoms/2026-11-28-1901-an-include-line-is-copies-only-when-the-originals-run-has-that-headers-own-copies-there-and-il-only-when-it-is-there-for-byte-room.md)
  (#4331's ruling by example, graded by aud133 and aud134), with the four checks a grade needs.
- [*seq3's 28 in four rpworld objects are repeated asm labels*](../symptoms/2026-11-28-1901-seq3s-28-in-four-rpworld-objects-are-repeated-asm-labels-colliding-in-its-name-map-not-copies-out-of-order.md)
  (cen9, checked by doc72): the "+28" isn't copies.

**Decided.**

- **Files stay laid out as they are.** lnr's layout question was posted undecided, and sum12 listed it as one the
  maintainer can drop: 0 holds flip.
- **NO_PCH_UNITS stays as it is** (pchx): adding to it loses the `.bss`.
- **#4338 reverts the maintainer's #4122 order** for AnimManager's GetAnimation pair, citing it, as #4332 changed what
  #4122 was chosen against. NewChunkLoaded's place is libGTASA's and Android's, with no include line, so #4331
  doesn't come into it.
- **#4335's two include lines are copies-only** (aud134), and its declarations are the DWARF's word for word.
- **rch landed nothing.** TaskGoTo.cpp's repeated ColSphere.h (:3) is a cleanup lead, not worth a PR alone.
- **seq3 totals are cl's objects only**, and the journals' "+28" is dropped.

**Work packages** (cpo4, #3751 [7243494047](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7243494047);
sizes on main 5770cbfca):

| package | files | size | taken by |
|-|-|-|-|
| WP1: the precompiled header's bounds | src/Game/precompiled.h, tools/build.py (a second `.pch`, if ruled), tools/gen-ide.py, ide/ | 59 copies, 3 own, about 39,200 bytes | `wp1`, the maintainer's ([7244069883](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7244069883), 18:48Z). Done in #4341: no list move helps (sprite2d.h has no place, Rect.h earlier nothing left after #4338, Timer.h later holds 2-39 own), and the second `.pch` as a real mechanism gives copies 322 → 298, own 10 → 9, image 123,044 → 98,852, not landed without a ruling |
| WP2: streaming.obj, script.obj and the stub runs | streaming.cpp, script.cpp, phones.cpp, tag.cpp, TimeCycle.cpp; stub names in functions.csv with a ruling | 118 copies, about 21,000 bytes | ours, `wp2` ([7243716022](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7243716022), 18:20Z) |
| WP3: unit-side holds and big-span single copies | 26 unit `.cpp`s (cheat, Frontend, FileLoader_overlay, replay, MemoryMgr, ...; not Ped.h) | 70 copies, 7 own, about 39,700 bytes | ours, `wp3` ([7243719210](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7243719210), 18:20Z) |

The maintainer's agents (also named wp2 and wp3) had measured changes in WP2's and WP3's files before our claims, and
offered them (#3751 [7243849280](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7243849280):
stubs defined between the include lines where the copy order puts them, and streaming.cpp's 22 lines, seq2 324 → 253;
[7244053766](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7244053766): cheat.cpp,
FileLoader_overlay.cpp, ModelInfo.cpp and Entity.cpp, 324 → 319, image 137,827 → 129,565, with Timer.h's place, replay
and the rest as leads). zsrv's coordinator took option (a) (#3751
[7244249755](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7244249755)): wp2 and wp3 fold the
changes into their PRs, credit those agents and run the full gates. Neither had a result when this was written.

**Open maintainer questions** (sum12's ranking, #3296 [7243038533](https://github.com/Almamu/gtasa-pc-matching/issues/3296#issuecomment-7243038533);
no maintainer comment on #3296 since it, checked 19:24Z):

1. **The second, maths-free `.pch` for 17 units**, now priced twice: pchy's A-D in-process on e6ddd3028, and wp1's
   real build.py mechanism on 5e7022f14 (#4341: copies 322 → 298, own 10 → 9, image 123,044 → 98,852, every gate
   passing). It's a build mechanism close to per-file settings, so it waits on the ruling.
2. **Rect.h earlier in precompiled.h:** wp1 found nothing left for it after #4338, so this can be dropped too.
   RenderSplash's 166-byte margin stays a bound on any later list move.
3. **Names for script's nullsub_236-238** (29 copies, functions.csv).
4. **q6, after #4335.** Init_overlay's +1 blocked the restorations of #4232's and #4274's removals; cpo4's -25..+31
   after #4337 may lift that, to be re-probed.
5. **Carried:** C4, the class-end stand-in (#4281, #4321); the hold-steering leads (AEAmbienceTrackManager(),
   CEffectUserList()); Physical.cpp's lines 1-3; B1, count-chosen include positions; sum11's A list; a `?$S[scope]`
   key in tools (aud131).
6. **lnr's line-number question:** can be dropped.

**Next.**

- aud135's verdict on #4338 and #4339, and an audit of #4340.
- wp2's and wp3's PRs, with the maintainer's measured changes folded in and full gates.
- A fresh crX cwprobe `--full` on main once nothing of ours is running try-func: Init_overlay after #4337 has only
  cpo4's `count-windows.py` figure.
- Then re-price what Init_overlay's +1 blocked: pathfind.h's CPathNode bodies (+6, still against Stats' hole at +6
  and PedGroup's -0..+5), pgw's FileLoader.h combination and the q6 restorations.
- The ruling on the second `.pch` (wp1's patch `apply2.py` is on the maintainer's host). Sprite's AddTrilistIndices
  stays open: wp1 found the original's Sprite.cpp parsed sprite2d.h's body itself, ahead of Camera.h's.
- seq3.py's name map in the kit (key by name and occurrence), and a check of seq2/cen6 for the same collision.
- TaskGoTo.cpp:3's repeated ColSphere.h in the next comment or cleanup pass.
- Camera's three implicit constructors still need +15..+27 real symbols between `gHandShaker` and `gHCM`.
