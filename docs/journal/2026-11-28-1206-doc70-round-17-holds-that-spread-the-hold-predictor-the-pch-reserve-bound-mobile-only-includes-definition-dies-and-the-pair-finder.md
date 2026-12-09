# 2026-11-28: doc70, round 17: holds that spread, the hold predictor, the .pch reserve bound, mobile-only includes, definition DIEs and the pair finder

**Done.** Docs for round 17, after doc69's
[round 16](2026-11-28-0940-doc69-round-16-the-pedgroup-chain-count-chosen-includes-hold-steering-forms-precompiled-markers-and-the-census.md).
This round adds six symptom files and a "Since then" to
[11-25-1428](../symptoms/2026-11-25-1428-a-precompiled-inline-holds-its-caller-when-its-offset-in-the-creators-il-is-past-the-callers-offset-in-the-units.md),
the offset rule. Every merged PR below has the same bytes (build.py `matches`, 23343eaae1b8ec10). Copy counts are seq3.
The maintainer's fleet merged no PR and wrote no docs after 09:30Z. Its last merged PR is #4313 (06:18Z), #4308 is still
a draft, and cen8 found no live claim of theirs up to 11:47Z.

| PR | pass | what | audit |
|-|-|-|-|
| #4317 | doc69 | docs, round 16 | docs |
| #4318 | sml2 | CVehicle::GetIsLawEnforcer, CVehicleModelInfo::SetComponentsToUse and GetWheelScale at libGTASA's DWARF places: 317 → 314 | aud126 ([7237948391](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7237948391)): **sound**. One slip: carai went 6 → 5, not 7 → 6 |
| #4319 | vtg2 | TaskCollisionResponse.h ahead of TaskAnims.h in TaskCollisionResponse.cpp, and the header without Entity.h and AnimBlendAssociation.h: 314 → 309 | aud127 ([7238612572](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7238612572)): **sound**, the drop **backed**. Optional nit: say in the header why Android has Entity.h (Serialize) |
| #4320 | hld4 | AudioEngine.cpp's and AEVehicleAudioEntity.cpp's include orders from the original's holds and copies: 314 → 305 on its own base, own 16 → 15 | aud128 ([7238737678](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7238737678)): **sound**. Two of its lines are copies-only, a question for the maintainer |
| #4321 | dfp | CRect's in-class bodies in libGTASA's definition order: seq3 300 unchanged, 3 pairs fixed | aud129 claimed it ([7238652522](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7238652522)). No verdict when this was written |

#4319 and #4320 merged together: 314 → 309 → 300, and main's objects differ from #4320's alone only in
TaskCollisionResponse.obj (aud128).

No-PR passes:

- **aud126, aud127 and aud128**, the strict audits above;
- **hld5**, the whole-program hold predictor (#3750
  [7238726871](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7238726871));
- **cen8**, the census on 9db0046b3 (#3750
  [7238872713](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7238872713)).

**Counts** (doc70, fresh on main 9db0046b3 = #4321, 11:50-11:55Z, serial; zsrv's scratch `fm/doc70/m/`). They agree
with cen8's on the same commit. The figures in brackets are doc69's on cd9f04a8d.

- **Build:** build.py `matches` (23343eaae1b8ec10), before and after the LINK 7 image check.
- **Own functions:** `link7.py --compare` gives **15** of 11746 out of place, in 9 of 473 objects (16 in 10). #4320
  placed CAEVehicleAudioEntity() at 4f63e0.
- **seq3:** **300** in 93 of cl's objects (317 in 98), plus 28 in four rpworld library objects.
  - The biggest are streaming 40, IplStore 19, carctrl 17, AnimManager 15, Camera 11, script 10 and replay 10.
  - AudioEngine, AEVehicleAudioEntity, TaskCollisionResponse and garages have 0. carai has 5, Physical 4, PedGroup 4,
    EventHandler 3, cheat 3, PedIntelligence 2 and Events 1.
- **Bytes in place:**
  - `.text` **0x3fd3a2 of 0x42afd9 (95.71%)** (95.48%), the first off still at 404190 (IplStore.obj);
  - `.rdata` **0x47aee of 0x47eda (99.66%)** (99.62%), the first off still at 858b10 (AEWeaponAudioEntity.obj);
  - `.data` 100%.
- **Objects at the original's address:** `.text` **790** of 883 (785), `.rdata` **336** of 341 (334).
- **Strict** (cen7's `strict.sh` steps: a rebuild and the real link, then aud121's strict.py):
  - all objects: **18,637** of 20,759 at the original's address (18,452), **16,452** byte-exact (16,174);
  - of the 2,185 that differ, 1,664 differ only in pointers to the same symbol, and 521 are library functions with no
    functions.csv size;
  - cl's objects: 13,743 of 15,865 at address (13,558), 12,083 byte-exact (11,806);
  - 0 suspect, 0 unverified.
- **Other:**
  - COMDATs from another object's run: 0 of 16173;
  - 41 of the SecuROM pass's 204 functions are off their address;
  - data-coverage is 0x0 of asm/'s 0xc3 data bytes;
  - "LINK's address minus the original's" changes at **542** places (591).
- **LINK 7 image:** `build.py --link-only --link7` gives **202,375** bytes differing (compact) and **200,366**
  (patched), from 213,863 and 211,820. The SecuROM pass can't rewrite 39 of the compact exe's 204 functions and 8 of the
  patched one's 10. That command leaves LINK's image in `build/gta_sa_original.exe`
  ([11-20-1525](../symptoms/2026-11-20-1525-after-a-failed-build-copy-the-compact-exe-over-build-gta-sa-original-exe-before-trusting-try-func.md)),
  so the counts ran first and build.py ran again after it, ending `matches`.
- **Issues:** **27 open** (gh, 11:56Z): 20 FAKEMATCH issues and #2746, #3296, #3736, #3739, #3740, #3741 and #3750,
  the same as doc69's. `git grep 'FAKEMATCH (#' -- src` gives 32 lines across 20 issues. No PR this round added or
  removed a tag.
- **Rooms:** not re-measured here. aud126, vtg2, hld4 and dfp each ran cwprobe `--full`, and every 64-shift map
  stayed identical, so doc69's rooms stand: gangwars -31..+0, train -31..+17, Init_overlay -31..+7, TaskPolice
  -20..+32, EventHandler -24..+30, AEPedSpeech -17..+32, TaskAttack -31..+21, Camera -6..+6, Stats -4..+4, PedGroup
  -1..+4 and ControllerConfig -0..+12.

**Learned.** One file per finding, all 2026-11-28-1157:

- [*A held body holds every body that inlines it*](../symptoms/2026-11-28-1157-a-held-body-holds-every-body-that-inlines-it-so-caesound-holds-each-audio-entity-constructor-and-a-destructor-that-only-calls-doesnt-wait.md)
  (hld4's black boxes h1-h4, aud128's h5-h7, #4320). CAESound() → CVector() holds every audio entity constructor, and
  destructors that only call ~CAESound don't wait. It extends 11-25-1428, which now has a "Since then".
- [*hld5's whole-program hold predictor*](../symptoms/2026-11-28-1157-hld5s-whole-program-hold-predictor-p-f-s-puts-our-order-right-but-for-1697-of-24810-functions-and-a-call-to-a-waiting-out-of-line-function-waits-too.md).
  P+F+S takes the functions out of place from 5,545 to 1,697 of 24,810. It corrects hld4: a call to a waiting
  out-of-line function does spread the hold. It misses virtual inline bodies that only a vtable reaches.
- [*fluff's and WeaponInfo's first records sit below the 0x438 reserve*](../symptoms/2026-11-28-1157-fluffs-and-weaponinfos-first-records-sit-below-the-pchs-0x438-reserve-so-no-pch-that-holds-cvector-or-cmatrix-keeps-them-in-pass-1.md)
  (hld5's bounds), as evidence for the maintainer's `.pch` decision.
- [*An include no PC inline body dereferences can be a mobile-only edit*](../symptoms/2026-11-28-1157-an-include-that-no-pc-inline-body-dereferences-can-be-a-mobile-only-edit-so-check-which-bodies-libgtasas-dwarf-inlines-its-members-from.md)
  (aud127). Android's Entity.h in TaskCollisionResponse.h serves Serialize() bodies PC doesn't have.
- [*libGTASA's definition DIEs*](../symptoms/2026-11-28-1157-libgtasas-definition-dies-say-where-a-body-sits-apart-from-where-its-declared-and-most-pairs-with-no-single-dwarf-line-were-overloads-or-folded-constructors.md)
  (dfp's defdie.py). Of the 24 pairs with no single line, only CRect's and CPathNode's had bodies after their class.
  The file covers #4321's class-end stand-in and pathfind's count-blocked bodies.
- [*inv.py, the inline-pair finder*](../symptoms/2026-11-28-1157-inv-py-lists-a-classs-inline-copies-written-in-the-reverse-of-the-originals-order-and-checks-each-pair-against-libgtasas-dwarf.md)
  (sml2). Its 69 pairs split 18 / 27 / 24, and #4318 made its three moves.

**Decided.**

- **#4319's header half follows the original's copies, not Android's text** (vtg2's judgement, stated in the PR).
  aud127 graded it backed, on the Serialize reason and the absence of holds, as #4314's Pools.h drop was.
- **#4320 landed with its two copies-only lines** (AEScriptAudioEntity.h, AECollisionAudioEntity.h), the #4315 kind.
  They're readable, used by the unit and backed by two of the original's runs. Whether hold-derived and copies-only lines
  are steering is the maintainer's call, flagged in hld4's outcome.
- **#4321 uses the class-end stand-in, not the literal out-of-class form**, which breaks count windows. It falls with
  #4281's under sum10's C4 if the maintainer rules otherwise.
- **hld5 landed nothing.** None of the holds it explains has a backed include move.
- **pathfind's CPathNode bodies, the PedGroup Chat group and CPedStuckChecker's constructor wait on count room**. Each
  breaks PedGroup 5f8180 (vtg2, dfp).

**Open maintainer questions** (sum10, #3296 [7236231094](https://github.com/Almamu/gtasa-pc-matching/issues/3296#issuecomment-7236231094),
with its new and carried items as doc69 lists them. There's no answer on #3296 since, as of 11:47Z):

- **New this round:**
  - **The `.pch` evidence** (hld5): fluff's and WeaponInfo's records can't stay in pass 1 under any `.pch` holding
    CVector() or CMatrix(), and cheat's run fits a `.pch` without matrix.h. This is input to pcho's C1 and C2 and to
    uil2's two places (#3751 [7234977243](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7234977243)).
    cen8 prices the decision at about 150 copies and 5 own functions.
  - **aud128's copies-only lines** in AudioEngine.cpp, and hld4's first-include moves derived from holds.
  - **The CEffectUserList lead** (hld5): CEffectUserList() is held by its call to Flush, which 2DEffect.h defines
    after the class (src/Game/Renderer/2DEffect.h:412). Flush's body ahead of the constructor steers a hold, the same
    kind as the AEAmbienceTrackManager lead.
  - **The Physical SetNormal lead** (hld5): the original's run fits Android's Physical.cpp, Physical.h first and
    ColPoint.h at its :23. But Physical.cpp's lines 1-3 are the maintainer's own (edfceda33, e585049aa, 143b137a2),
    so it's left for them.
- **Carried:** C4 now covers #4321's Rect.h as well as #4281's BaseModelInfo.h. The rest are as doc69 lists them: q6
  and the count-chosen include positions first, then pcho's C1 and C2, own17's D1 and D2, the strict count in
  `link7.py --compare`, the AEAmbienceTrackManager lead and the LINK 7 flip (#4308).

**Next.**

- aud129's verdict on #4321.
- cen8's unclaimed list, 23 rows in groups A-F that need no new symbol (7238872713). Run hld5's `sim.py --unit --seq` on each
  before a build, and re-dump the unit's IL if its includes changed since d1f5cfb50. Task and Events rows are weak.
- The model's gap: place virtual inline bodies that only a vtable reaches (Events 179, TaskBasic 95, TaskGoTo 63).
- The own functions left with leads: replay's 5 (forward calls and S waits) and StencilShadows' 2 (TransformIntoWorldSpace
  waits).
- cheat's SetOrientation (439a80) has no backed include line. It waits on the `.pch` decision.
- PedGroup's room (-1..+4) gates the Chat group (it needs +6..+11), CPedStuckChecker's constructor and pathfind's four
  CPathNode bodies (with Stats'). gangwars still has no upward room.
- Optional, from aud127: the Serialize reason in TaskCollisionResponse.h's comment, which is byte-neutral.
- The maintainer's answers above. The `.pch` decision reaches the most copies.
