# 2026-11-28: doc69, round 16: the PedGroup.h chain, count-chosen includes, hold-steering forms, precompiled copies as markers, and the census

**Done.** Docs for round 16, after doc68's
[round 15](2026-11-28-0521-doc68-round-15-events-h-from-the-copy-runs-readers-that-only-agree-strict-text-checks-discarded-copies-and-the-pch-decision.md).
This round adds five symptom files and four additions to earlier tools files. The maintainer's fleet wrote entries
of its own, linked below and not repeated here. Every merged PR below has the same bytes (build.py `matches`,
23343eaae1b8ec10). Copy counts are seq3 for zsrv's PRs. For the maintainer's they're the maintainer's own figure,
cpo2's seq2, which is on another scale.

| PR | fleet | pass | what | audit |
|-|-|-|-|-|
| #4307 | maintainer | | Creative's EAX Unified `eax.lib` in place of config/imports/eax.def, from a new `deps/eax-unified` (docs/third-party.md) | the maintainer's gates. The machine side is the deps file's (below) |
| #4308 | maintainer | lsw | **draft**: `LINK7_BY_DEFAULT = True` (below) | open |
| #4309 | zsrv | doc68 | docs, round 15 | docs |
| #4310 | maintainer | own17 | AEDoorAudioEntity.cpp in libGTASA's definition order, PlayDoorSound last: own 17 → 16 ([its entry](2026-11-28-0530-own17-census-of-the-17-aedoor-in-libgtasas-order-and-the-two-decisions.md)) | the maintainer's gates |
| #4311 | zsrv | evh4 | comments only: Events.cpp's "brought in neither" says what Events.obj shows, and EventHandler.cpp's 4b7ec0-4b7ed0 run is Placeable.h's. The PedGroup.h tail drop was measured and not landed (`.text` in place -7) | evh4's gates: objects differ only in debug and timestamp bytes |
| #4312 | maintainer | uil2 | ClothesBuilder.cpp's OctTree.h after handy.h: 391 → 390 ([its entry](2026-11-28-0542-uil2-per-unit-il-gaps-ahead-of-the-precompiled-copies-and-clothesbuilders-octtree-h.md)) | the maintainer's gates |
| #4313 | maintainer | cpx | Collision's four constructors named in emission order, AudioFileQT's and AEVorbisDecoder's definitions at the original's holds: 391 → 386 ([its entry](2026-11-28-0600-cpx-the-copies-no-rule-explained-collisions-four-constructors-misnamed-audiofileqts-held-pair-and-what-has-no-backed-form.md)) | the maintainer's gates |
| #4314 | zsrv | evh5 | PedAttractor.h without Pools.h, its operator new/delete in PedAttractor.cpp, PedGroup.h out of Events.h's tail: seq3 332 → 326 | aud124 ([7235962022](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7235962022)): **sound**. PedGroup.cpp's include block is a count-chosen payment, a question for the maintainer |
| #4315 | zsrv | inc4 | include lines from the units' copy runs in PedIntelligence.cpp, PedAttractor.cpp, Main.cpp and script.cpp: 326 → 318 | aud125 ([7237122122](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7237122122)): **sound**. All 26 cwprobe maps are identical at all 64 shifts |
| #4316 | zsrv | hld3 | Events.cpp's CEventPotentialWalkIntoFire::AffectsPed at libGTASA's DWARF place: 318 → 317 (326 → 325 on its own base) | aud125: **sound** |

No-PR passes:

- **aud124 and aud125**, the strict audits above.
- **cen7**, the census on 0427f2780 (#3750 [7236143111](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7236143111)).
- **sum10**, the addendum on #3296 ([7236231094](https://github.com/Almamu/gtasa-pc-matching/issues/3296#issuecomment-7236231094)).
- **zsrv's coordinator's correction** to hld3's outcome (#3750 [7236727919](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7236727919)).

**Counts** (doc69, fresh on main cd9f04a8d = #4316, 09:25-09:29Z; zsrv's scratch `fm/doc69/m/`):

- **Build:** build.py `matches` (23343eaae1b8ec10), before and after the LINK 7 image check, with `deps/eax40`,
  `deps/eax-unified` and `deps/oggvorbis-win32sdk-1.0.1` linked.
- **Own functions:** `link7.py --compare` gives **16** of 11746 out of place, in 10 of 473 objects. doc68 had 17 of
  11744 in 11. #4310 placed AEDoor's AddAudioEvent, and #4314 made the two CPedAttractor operators own functions,
  both in place.
- **seq3:** **317** in 98 of cl's objects (339 in 104 at doc68's), plus 28 in four rpworld library objects.
  - The biggest are streaming 40, IplStore 19, carctrl 17, AnimManager 15, Camera 11, script 10 and replay 10.
  - Events.obj has 1 (4 at doc68's), EventHandler.obj 3, PedIntelligence.obj 2 and PedGroup.obj 4.
- **Bytes in place:**
  - `.text` **0x3fac9d of 0x42afd9 (95.48%)** (95.42%), the first off still at 404190 (IplStore.obj);
  - `.rdata` **0x47a82 of 0x47eda (99.62%)**, unchanged, the first off still at 858b10 (AEWeaponAudioEntity.obj);
  - `.data` 100%.
- **Objects at the original's address:** `.text` **785** of 883 (779), `.rdata` 334 of 341 (the same).
- **Strict** (aud121's strict.py on the real link, `.text` functions of the map):
  - all objects: **18,452** of 20,759 at the original's address, **16,174** byte-exact;
  - of the 2,278 that differ, 1,757 differ only in pointers to the same symbol, and 521 are library functions with no
    functions.csv size;
  - cl's objects: 13,558 of 15,865 at address, 11,806 byte-exact;
  - 0 suspect, 0 unverified.

  doc68 had no strict count. cen7's on 0427f2780 was 16,126 byte-exact.
- **Other:**
  - COMDATs from another object's run: 0 of 16173;
  - 41 of the SecuROM pass's 204 functions are off their address;
  - data-coverage is 0x0 of asm/'s 0xc3 data bytes;
  - "LINK's address minus the original's" changes at 591 places (638 at doc68's).
- **LINK 7 image:** `build.py --link-only --link7` gives **213,863** bytes differing (compact) and **211,820**
  (patched). doc68 had 216,980 and 214,937.
- **Issues:** **27 open** (gh, 09:24Z): 20 FAKEMATCH issues and #2746, #3296, #3736, #3739, #3740, #3741 and #3750, the
  same as doc68's. `git grep 'FAKEMATCH (#' -- src` gives 32 lines across 20 issues. No PR this round added or
  removed a tag.
- **Rooms** (cwprobe `--full`, aud125 on cd9f04a8d; #4315 and #4316 change none; aud124 has #4314's):

  | unit | room | change since doc68 |
  |-|-|-|
  | gangwars | **-31..+0** | was -12..+32. **No upward room** |
  | train | -31..+17 | was -22..+32 |
  | Init_overlay | -31..+7 | was -18..+32 |
  | TaskPolice | -20..+32 | was -0..+32 |
  | EventHandler | -24..+30 | was -5..+32 |
  | AEPedSpeech | -17..+32 | was -4..+32 |
  | TaskAttack | -31..+21 | was -31..+30 |
  | Camera, Stats, PedGroup, ControllerConfig | -6..+6, -4..+4, -1..+4, -0..+12 | |

**Learned.** One file per finding, all 2026-11-28-0933:

- [*A header that includes another only for an in-class body*](../symptoms/2026-11-28-0933-a-header-that-includes-another-only-for-an-in-class-body-puts-that-headers-copies-ahead-in-every-reader-so-moving-the-body-to-its-cpp-breaks-the-chain-and-places-the-copies.md)
  (evh4, evh5, aud124). It covers the PedGroup.h → PedAttractor.h → Pools.h chain and how the operator bodies moved to
  the .cpp, which libGTASA's DWARF backs. It also covers the copies now at 5eafd0/5eafe0 and 4abf70/4abf80, and evh4's
  -7, a chance match that a shift lost.
- [*An include block placed by a count sweep is honest but not evidence*](../symptoms/2026-11-28-0933-an-include-block-placed-by-a-count-sweep-is-honest-but-not-evidence-of-the-originals-place-so-whether-it-is-steering-is-the-maintainers-call.md)
  (aud124). It covers PedGroup.cpp's World.h/fxSystem.h/Pools.h/TaskBasic.h block and its precedent in #4063, #4076
  and #4131, and why it's honest and still not evidence. The maintainer's question is open.
- [*A same-bytes form that only moves a hold is a steering choice*](../symptoms/2026-11-28-0933-a-same-bytes-form-that-only-moves-a-hold-is-a-steering-choice-not-the-case-where-pcs-bytes-accept-only-one-form.md)
  (hld3, the coordinator's correction). It covers AEAmbienceTrackManager's constructor against #4316's DWARF move, and
  hld3's cause for each of the other 27 holds.
- [*A precompiled copy written at its first user's place backs the include*](../symptoms/2026-11-28-0933-a-precompiled-copy-written-at-its-first-users-place-backs-the-include-that-brings-that-user-and-cwprobe-maps-identical-at-all-64-shifts-show-no-hidden-payment.md)
  (inc4, aud125). It covers Ped.h's place by CVector2D operator- at 5fe9a0, the TaskGoTo.h lead and why Android's lists
  don't count against it. It also covers the 64-shift map comparison as proof that no payment is hidden.
- [*cen7's census by cause*](../symptoms/2026-11-28-0933-cen7s-census-by-cause-162-of-the-379-copies-left-wait-on-the-maintainer-and-89-unclaimed-need-no-symbol.md).
  379 copies are left: 162 blocked and 217 unclaimed, 89 of those needing no symbol.
- Tools, added to earlier files:
  - [the deps file](../symptoms/2026-11-28-0514-a-new-sdk-under-deps-has-to-reach-the-main-checkout-and-every-worktree-or-their-builds-fail-at-its-first-include-once-the-pr-merges.md):
    `eax-unified` was fetched (sha256 0c18782e...), linked into the live worktrees and added to `new-worktree`'s
    list, so a worktree needs every folder any merged PR added;
  - [11-15-0251](../symptoms/2026-11-15-0251-parallel-try-func-runs-poison-the-compile-cache-and-source-lines-move-no-window.md):
    a sweep that rewrites the source still can't run in parallel after tl2's fix (evh5's caveat);
  - [11-20-1525](../symptoms/2026-11-20-1525-after-a-failed-build-copy-the-compact-exe-over-build-gta-sa-original-exe-before-trusting-try-func.md):
    `build.py --link-only --link7` leaves LINK's image in `build/gta_sa_original.exe`, so link7.py refuses and
    try-func compares against it (cen7's trap);
  - [the strict file](../symptoms/2026-11-28-0514-a-strict-text-check-compares-each-function-at-its-own-address-byte-for-byte-with-pointers-resolved-by-name-and-catches-identical-getters-of-a-shifted-block-counted-in-place.md):
    cen7's emulated read gave the same counts but 7,198 unverified pointers.

**The maintainer's fleet** (05:00Z on; #3750 and #3751). Ours kept off their files, and each claim named the other
fleet's.

- **own17** (#4310): the 17 own functions, each with its cause and lever, and Wanted's and nullsub_409's decisions
  (D1, D2) built and measured but not landed.
- **uil2** (#4312): no unit-side cause for the precompiled copies of AnimManager, IplStore, pathfind, streaming or
  carctrl. Each needs the maths headers earlier in the `.pch` and Streaming.h (or Timer.h, FileMgr.h) later, and
  Gangs.cpp pins Streaming.h.
- **cpx** (#4313): Collision's four `mov eax, ecx; ret` constructors named in cl 13's emission order, plus two rules:
  [a waiting `??_G` ends pass 1](../symptoms/2026-11-28-0533-cpx-a-g-that-waits-comes-out-at-the-end-of-pass-1-ahead-of-the-held-functions-so-own-functions-after-it-in-the-original-were-held.md)
  and [Bmx's virtuals and templates used only by held functions](../symptoms/2026-11-28-0533-cpx-a-virtual-inline-after-the-anchors-other-virtuals-in-the-original-had-its-body-after-the-functions-ahead-of-it-and-a-template-used-only-by-held-functions-comes-out-ahead-of-them.md).
- **#4307** changed docs/third-party.md for `deps/eax-unified`.

**The LINK 7 switch, as a draft** (#4308, lsw, opened 05:22Z, not merged). It follows the user's decision of
2026-11-27/28: the final build is the sources and the original's tools only, LINK 7.0 linking cl 13's, VC6's and
ML 7's objects and the original libraries, with no order emulation.

- **What it changes:** `LINK7_BY_DEFAULT = True` in tools/build.py, with `--ld` for GNU ld's link. ide/ is
  regenerated. report.yml's LINK steps are gated. `link7.py --nonmatching --check` runs after
  `build.py --nonmatching --ld --link-only`. The docs name the default.
- **What stays:** the four asm/ files only ld's link needs, as check-relocation.py, securom.py and make-patch.py still
  link with ld.
- **The acceptance test:** `build.py` with LINK has to end `matches` for both exes, with every gate green. On
  05fc11ddc it differed by 216,980 and 214,937 bytes. The SecuROM pass refused 40 of 204 functions in the compact exe
  and 8 of 10 in the patched one.
- **Today:** on cd9f04a8d the image differs by **213,863** and **211,820** bytes, so the test still fails.
- **The process:** the draft is kept up to date by merging main, never rebasing. Its journal entry
  (2026-11-28-0511-lsw-*) is in the PR, not on main yet.

**Decided.**

- **The AEAmbienceTrackManager constructor isn't landed** (zsrv's coordinator, 7236727919). Its written-out form
  gives the same bytes as Android's `Reset();` and only moves the hold, so it isn't the 2026-11-27 ruling's case. The
  patch is a lead for the maintainer.
- **#4314's PedGroup.cpp block landed untagged**, by #4063, #4076 and #4131's precedent, with its count-chosen place
  stated in its comment. It falls with them if the maintainer rules otherwise.
- **The tail drop waited for the chain break** (evh4). Alone it lost 7 bytes of a chance match. Together they gained
  0x16a.
- **try-func and builds run one at a time** (the fleet's rule after evh5's caveat).

**Open maintainer questions** (sum10, #3296 [7236231094](https://github.com/Almamu/gtasa-pc-matching/issues/3296#issuecomment-7236231094);
no answer on #3296 as of 09:24Z):

- **New:**
  - 1: count-chosen include positions, readable or steering? (aud124)
  - 2: CTaskComplexSequence::GetTask's in-class body under #3833. Keeping it gives train -1..+32, dropping it
    -31..+1 (aud120).
  - 3: a strict byte-exact count in `link7.py --compare`, for the rel32 tolerance and the identical getters.
  - 4: pcho's C1 and C2, and own17's D1 and D2 (own 16 → 14, image -7,650).
- **Carried:**
  - q6, the removals of members the DWARF declares (load-bearing);
  - C1, precompiled.h naming headers already in its closure;
  - C3, 53ee00's label;
  - C4, #4281's class-end stand-in;
  - C5, #4255's and #4262's tags;
  - GUID_NULL, still hand-written in conversations.cpp;
  - the LINK 7 flip (#4308);
  - aud100's `? true : false`, q1(b) class K, q2 #4199, q3 script9's PCH, q4 text.cpp's rename, q5 486840
    `DrawDebugCube`, q7 Wanted, sum9's B4, and foldsymptoms with `--grow`.
- **Since sum10:**
  - the AEAmbienceTrackManager lead (7236727919);
  - uil2's choice between the two `.pch` places (#3751
    [7234977243](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7234977243)).

**Next.**

- PedIntelligence.obj's last 2: TaskGoTo.h's line (GetMoveState 5fea20) waits on CPedStuckChecker's constructor
  moving to PedIntelligence.cpp, where libGTASA and Android define it. That's a count question, as PedGroup's room is
  -1..+4.
- The 7 holds the original has and ours doesn't, cause unknown: AudioEngine's 5 entity constructors,
  AEVehicleAudioEntity's TwinLoop constructor and cheat's SetOrientation.
- The unclaimed rows that need no symbol, about 80 since #4315 and #4316: holds, include order (search list
  `fm/inc4/search-cpp.txt`), one header's order (pathfind's SetCoors 3, ClearTaskEventResponse), .cpp-local, and
  vtable groups (TaskCollisionResponse 4, PedGroup 3). Each needs a fresh cwprobe.
- **gangwars has no upward room** (-31..+0), and TaskPolice -20..+32. Any PR that adds a symbol ahead of gangwars'
  pins has to pay or wait.
- Optional, from aud124 and aud125:
  - an (RV)-style note and an Android-side issue for PedIntelligence.cpp's and PedAttractor.cpp's include lists;
  - Android's and the DWARF's unused `int n;` in CPedAttractor::operator new, which is byte-neutral.
- The maintainer's answers above. q6 and the include-position question come first, and pcho's C1 and C2 decide most of the 162 blocked copies.
