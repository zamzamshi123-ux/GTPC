# 2026-11-28: doc71, round 18: copies-only lines ruled, one copy shifting 155, line records, the three .pch files, guard renames and gap payments

**Done.** Docs for round 18, after doc70's
[round 17](2026-11-28-1206-doc70-round-17-holds-that-spread-the-hold-predictor-the-pch-reserve-bound-mobile-only-includes-definition-dies-and-the-pair-finder.md).
This round adds seven symptom files and fixes one figure in place in doc70's
[mobile-only include file](../symptoms/2026-11-28-1157-an-include-that-no-pc-inline-body-dereferences-can-be-a-mobile-only-edit-so-check-which-bodies-libgtasas-dwarf-inlines-its-members-from.md)
(10,661 → a gap of 10,717 on the /O2 `.pch`). Every merged PR below has the same bytes (build.py `matches`,
23343eaae1b8ec10). Copy counts are seq3 unless a row says seq2, the maintainer fleet's measure.

| # | by | what | audit |
|-|-|-|-|
| #4323 | maintainer | issue: FAKEMATCH, PlayerPed's nullsub_409 held by an invented dead call | - |
| #4324 | own17 (maintainer's fleet) | Wanted's fitted order and Placeable.h untagged, nullsub_409 tagged #4323, by the user's rulings: own 15 → 13, image 202,375 → 194,725 ([journal](2026-11-28-0800-own17-wanted-and-nullsub-409-placed-by-the-users-rulings.md)) | none of ours. aud130's combo measured it alone: seq3 300 → 298, own 15 → 13 |
| #4325 | inc5 | script9.cpp's, TaskEmergencyServices.cpp's and TaskGangs.cpp's include orders from the copy runs: 300 → 296 | aud130 ([7240049260](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7240049260)): **sound**, two comment nits (#4328) |
| #4326 | own18 | specialfx.cpp's `ms_directionArrows` and `CMirrors::MirrorNormal` at Android's places, `$S34 → $S32` renamed: seq3 -1 | aud131 ([7240246005](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7240246005)): **pass**, the rename is the documented step |
| #4327 | gng (maintainer's fleet) | docs: the Streaming.h contradiction is Gangs.cpp's and ClothesBuilder.cpp's own IL, E2 for a ruling ([journal](2026-11-28-1420-gng-the-streaming-h-contradiction-is-gangs-cpps-and-clothesbuilder-cpps-own-il-and-what-would-back-it.md)) | docs |
| #4328 | nit1 | comments from the round 17 audits and the 12:43Z ruling's wording, 6 files | objects differ only in debug info |
| #4329 | cam2 | `class CHeliCamSettings` at libGTASA's place: 293 → 291, `.text` in place +53,589 | aud132 ([7241403837](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7241403837)): **pass** |
| #4330 | unx | `CTaskComplexSeekEntityAnyMeans<T>::Clone` in libGTASA's form: 291 → 290 | aud132 (same comment): **pass**, the form backed by the text |
| #4331 | maintainer | issue: FAKEMATCH, Gangs.cpp's and ClothesBuilder.cpp's Ped.h lines stand in for the original's IL | - |
| #4332 | gng (maintainer's fleet) | Streaming.h after entryexits.h in the precompiled header, Ped.h lines tagged #4331: seq2 346 → 332, image 140,190 → 139,266 ([journal](2026-11-28-1610-gng-streaming-h-after-entryexits-h-with-gangs-cpp-and-clothesbuilder-cpp-ped-h-as-fakematch.md)) | none of ours |
| #4333 | inc6 | gamelogic.cpp's, script12.cpp's and TaskBasic.h's include lines from the copy runs: 290 → 287 | aud133 claimed it ([7241377112](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7241377112)) on top of #4332's `.pch`. No verdict when this was written |

#4328, #4329 and #4330 merged together, and aud132 found 2dec09b67's tree identical to their combined merge, so main
was the combo build. #4333 was gated on 2dec09b67, before #4332 changed the `.pch`; doc71's counts below are on both.

No-PR passes:

- **aud129** ([7239150347](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7239150347)):
  doc70's open #4321 is **sound**. libGTASA's literal Rect.h form gives the same copy order in all 476 objects but
  costs count windows, so it hangs on C4.
- **sum11**, the addendum to sum10 on #3296
  ([7239216057](https://github.com/Almamu/gtasa-pc-matching/issues/3296#issuecomment-7239216057)).
- **aud130, aud131 and aud132**, the audits above.
- **plc** ([7240901153](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7240901153), and
  #3751 [7240901385](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7240901385)): Placeable.obj's
  tail is blocked by 60 bytes of IL key, with no backed lever.
- **pgw** (count payments outside Camera, #3750
  [7240579799](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7240579799)) and **lnr** (line
  numbers in the IL keys) were still running when this was written.

**Counts** (doc71, fresh on main 694d8103f = #4333, 15:29-15:34Z, serial; zsrv's scratch `fm/doc71/m/`). The figures
in brackets are doc70's on 9db0046b3.

- **Build:** build.py `matches` (23343eaae1b8ec10), before and after the LINK 7 image check.
- **Own functions:** `link7.py --compare` gives **13** of 11746 out of place, in 7 of 473 objects (15 in 9). #4324 placed
  Wanted's WorkOutPolicePresence and PlayerPed's nullsub_409.
- **seq3:** **268** in 86 of cl's objects (300 in 93), plus 28 in four rpworld library objects. (Note, doc72: the 28
  aren't moves but repeated asm labels colliding in seq3's name map:
  [the seq3 file](../symptoms/2026-11-28-1901-seq3s-28-in-four-rpworld-objects-are-repeated-asm-labels-colliding-in-its-name-map-not-copies-out-of-order.md).)
  - The biggest are streaming 37, carctrl 17, AnimManager 13, IplStore 11, script 10, replay 10 and Camera 9.
  - IplStore went 19 → 11 with #4332. script9, TaskEmergencyServices, TaskGangs and TaskSeekEntity have 0.
    script12 has 5, PedGroup 4, pathfind 4, Physical 4, specialfx 3, Placeable 2, TaskBasic 2 and gamelogic 1.
- **Bytes in place:**
  - `.text` **0x40d097 of 0x42afd9 (97.19%)** (95.71%), the first off still at 404190 (IplStore.obj);
  - `.rdata` **0x47aee of 0x47eda (99.66%)**, unchanged, the first off still at 858b10 (AEWeaponAudioEntity.obj);
  - `.data` 100%.
- **Objects at the original's address:** `.text` **797** of 883 (790), `.rdata` **336** of 341, `.bss` 349 of 349.
- **Strict** (cen7's `strict.sh` steps: a rebuild and the real link, then aud121's strict.py):
  - all objects: **18,897** of 20,759 at the original's address (18,637), **16,779** byte-exact (16,452);
  - of the 2,118 at their address that differ, 1,597 differ only in pointers to the same symbol, and 521 are library
    functions with no functions.csv size;
  - cl's objects: 14,003 of 15,865 at address (13,743), 12,410 byte-exact (12,083);
  - 0 suspect, 0 unverified.
- **Other:**
  - COMDATs from another object's run: 0 of 16173;
  - 40 of the SecuROM pass's 204 functions are off their address (41);
  - data-coverage is 0x0 of asm/'s 0xc3 data bytes;
  - "LINK's address minus the original's" changes at **500** places (542).
- **LINK 7 image:** `build.py --link-only --link7` gives **139,178** bytes differing (compact) and **137,170**
  (patched), from 202,375 and 200,366. #4329 alone took 51,895 of that (aud132) and #4324 7,650 (own17). The SecuROM pass can't rewrite 39
  of the compact exe's 204 functions and 8 of the patched one's 10. That command leaves LINK's image in
  `build/gta_sa_original.exe`, so the counts ran first and build.py ran again after it, ending `matches`.
- **`.pch`:** C++'s /O2 `.pch` is now 050705fc0f440dfa (6a2f24a0de574344 before #4332). `CMatrix(float)` is at 18,771 and
  GetTranslate at 0x4cf9 on it, as before. The /Od one, 7eb8c34a455555e3, was written last.
- **Issues:** **29 open** (gh, 15:33Z): 22 FAKEMATCH issues (#4323 and #4331 are new) and #2746, #3296, #3736, #3739,
  #3740, #3741 and #3750. `git grep 'FAKEMATCH (#' -- src` gives 35 lines across 22 issues (32 across 20).
- **Rooms:** not re-measured. Every PR's cwprobe `--full` kept the 64-shift maps identical except #4329's, which moves
  only 518500's row (-15..+20 → -15..+8), so doc70's rooms stand: gangwars -31..+0, train -31..+17, Init_overlay
  -31..+7, TaskPolice -20..+32, EventHandler -24..+30, AEPedSpeech -17..+32, TaskAttack -31..+21, Camera -6..+6, Stats
  -4..+4, PedGroup -1..+4 and ControllerConfig -0..+12, with carctrl -31..+11 (aud129, unx). #4332 keeps every unit's
  symbol count, and gng's `count-windows.py --shifts -2:2` had every fragile function at 0. inc6's cwprobe ran on
  2dec09b67, before #4332. The two weren't re-probed together here.

**Learned.** One file per finding, all 2026-11-28-1540:

- [*An IL line record takes one byte of line below line 128 and three from 128 on*](../symptoms/2026-11-28-1540-an-il-line-record-takes-one-byte-of-line-below-line-128-and-three-from-128-on-so-a-pch-gap-hold-depends-on-the-files-line-numbers-not-only-its-order.md)
  (plc). Placeable.obj's tail is one reversed pair, 60 bytes of key, and a whitespace-only layout (x2) puts the whole
  object in order. Not landed: nothing backs a layout. lnr is taking this further.
- [*build/pch keeps three .pch files per header digest*](../symptoms/2026-11-28-1540-build-pch-keeps-three-pch-files-per-header-digest-and-the-od-one-is-written-last-so-name-the-o2-one-by-pch-path-and-read-waits-py-as-gaps.md)
  (unx). It settles doc70's GetTranslate note: hld5's 0x4cf9 is right, vtg2's 10,661 was an /Od gap. It also corrects
  own18's Placeable bound (18,715 → 18,771).
- [*One 16-byte copy out of place shifted 155 Camera functions*](../symptoms/2026-11-28-1540-one-16-byte-copy-out-of-place-shifted-155-camera-functions-by-0x10-so-rank-a-misplaced-copy-by-the-span-it-shifts-not-its-size.md)
  (cam2, aud132): 51,895 image bytes from two 16-byte copies, and why the count cost fell on `"BUSTED"` alone.
- [*Since the 12:43Z ruling, an include line placed by the original's copy run goes in untagged*](../symptoms/2026-11-28-1540-since-the-12-43z-ruling-an-include-line-placed-by-the-originals-copy-run-goes-in-untagged-with-a-comment-and-libgtasas-file-tables-cant-place-one.md)
  (inc5, inc6, aud130), against IL-only lines (#4331) and payments, and libGTASA's first-reference file tables.
- [*Moving a global past a function renumbers its static guard*](../symptoms/2026-11-28-1540-moving-a-global-past-a-function-renumbers-its-static-guard-so-rename-the-config-data-row-and-check-it-with-reorder-pys-renames.md)
  (own18, aud131), with reorder.py's `renames()` as the check.
- [*A template Clone that calls a setter waits for the setter's copy*](../symptoms/2026-11-28-1540-a-template-clone-that-calls-a-setter-waits-for-the-setters-copy-and-libgtasas-inlined-frames-say-whether-the-original-called-it-or-assigned-the-member.md)
  (unx, aud132, #4330).
- [*A cost on the gap between two count keys can't be paid by a header declaration*](../symptoms/2026-11-28-1540-a-cost-on-the-gap-between-two-count-keys-cant-be-paid-by-a-header-declaration-which-moves-every-key-alike-so-the-payment-has-to-be-real-symbols-between-them.md)
  (cam2): Camera's three implicit constructors need +15..+27 real symbols between `gHandShaker` and `gHCM`.

**Decided.**

- **Copies-only lines land untagged with a comment** (the 12:43Z ruling), so #4325's TaskGangs.cpp and #4333's three
  went in as such. IL-only lines are FAKEMATCH (#4331, the user's ruling on gng's E2), and pickups.cpp's Pad.h stays out.
- **#4329 took the `"BUSTED"` cost** (-52), as no room changed but 518500's own.
- **Placeable's x2 layout isn't landed or proposed** (plc). It's a layout picked for its keys.
- **unx's three other backed moves wait on count room**: GrassRenderer's GenPointInTriangle out of class (libGTASA's
  ?:156, all of Init_overlay's room), script10's VehicleModelInfo.h plate bodies (:735/:740/:745, shifts six windows by 4)
  and Entity's CPtrListSingleLink Adds out of class (?:124/?:173). EventHandler's ~45-body block (:1562-1889) wasn't tried.
- **cam2's ~CVehicleCamTweak isn't landed**: it costs 0 on counts but reverses streaming's GetMatrix / `operator+=`
  pair.

**Open maintainer questions.**

- **What the 12:43Z ruling answered** (#3750 [7239428035](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7239428035),
  with #4324): sum11's B3, copies-only include lines (untagged, with a comment), and own17's D1 and D2 (Wanted untagged,
  nullsub_409 FAKEMATCH under #4323). The user's ruling on gng's E2 answered the IL-only kind (FAKEMATCH, #4331).
- **Still open from sum11** ([7239216057](https://github.com/Almamu/gtasa-pc-matching/issues/3296#issuecomment-7239216057)),
  with no maintainer comment on #3296 since it:
  - the `.pch` decision, pcho's C1/C2 (about 150 copies and 5 own functions by cen8's count). #4332 moved Streaming.h,
    but matrix.h's and Vector.h's places, and fluff's and WeaponInfo's /Yu, are still open, and plc's Placeable bound now
    pulls against hld3's gaps;
  - names for script's nullsub_236-238 (29 copies, functions.csv);
  - C4, the class-end stand-in (#4281, #4321);
  - the hold-steering leads (AEAmbienceTrackManager(), CEffectUserList());
  - Physical.cpp's lines 1-3, the maintainer's own;
  - B1, count-chosen include positions (aud124's payment question), now with cam2's exact Camera price;
  - carried: B2, B3's strict count in `link7.py --compare`, q6, C1, C3, C5, GUID_NULL and the LINK 7 flip (#4308 is
    still a draft).
- **New:**
  - **lnr's line-number question** (not posted yet): may a file be laid out, blank lines and comments only, so each
    function sits at libGTASA's line, and is that evidence or steering? For: the target is fixed outside, and the
    keys do depend on lines. Against: PC's text isn't libGTASA's, nothing in gta_sa.exe gives PC's lines, and the
    record count depends on line breaks and braces, which the DWARF doesn't give.
  - **A `?$S[scope]` key in tools** (aud131), which would end the hand renames of renumbered guards.

**Next.**

- aud133's verdict on #4333, on #4332's `.pch`.
- pgw's payments for PedGroup's Chat group (+6..+11), CPedStuckChecker's constructor and pathfind's CPathNode bodies;
  lnr's results.
- Re-dump IL before using hld5's `sim.py` again: #4332 changed the `.pch` (name the /O2 one by `pch_path`).
- Camera's three implicit constructors: +15..+27 real symbols between `gHandShaker` and `gHCM`, if any backed ones
  turn up.
- The header-level lines left: TaskGoTo's pathfind.h in Ped.h (ControllerConfig 52fe10, room -0..+12) and script.cpp's
  Pad.h (a line in Camera.h, BaseModelInfo.h or Entity.h).
- replay's own functions and StencilShadows' two (a `.pch` hold), and FileLoader_overlay's templates (an upstream hold):
  own18 found no backed lever.
- Optional: #4319's body and comment still quote 10,661; the right figure is a gap of 10,717.
- The maintainer's answers above. The `.pch` decision still reaches the most copies.
