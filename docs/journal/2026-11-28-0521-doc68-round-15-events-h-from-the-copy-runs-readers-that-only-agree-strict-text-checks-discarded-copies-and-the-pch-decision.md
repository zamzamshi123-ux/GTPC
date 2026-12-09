# 2026-11-28: doc68, round 15: Events.h from the copy runs, readers that only agree, strict `.text` checks, discarded copies and the precompiled header decision

**Done.** Docs for round 15, after doc67's
[round 14](2026-11-28-0155-doc67-round-14-inline-spelling-by-symbol-binding-header-bodies-as-count-room-pr-pairs-and-the-rdata-knot-undone.md).
This round adds five symptom files, one addition to an earlier file, and this entry. The maintainer's fleet wrote
its own entries, and this one points to them rather than repeating them (see below). Every merged PR below has the
same bytes (build.py `matches`, 23343eaae1b8ec10). Copy counts are seq3 for zsrv's PRs and the maintainer's own
figure (cpo2's seq2, another scale) for theirs.

| PR | fleet | pass | what | audit |
|-|-|-|-|-|
| #4298 | maintainer | iatc | the dump's IAT values and the delay-load names' padding out of asm/, into config/ ([its entry](2026-11-28-0134-iatc-the-dumps-iat-values-and-the-delay-load-padding-out-of-asm-into-config.md)) | the maintainer's gates (doc67's counts are on its parent) |
| #4299 | maintainer | sdki | the Ogg Vorbis SDK 1.0.1's vorbisfile.h and vorbisfile.lib in place of our declarations; both new SDKs fetched and packaged ([its entry](2026-11-28-0132-sdki-the-ogg-vorbis-sdks-vorbisfile-h-and-vorbisfile-lib-in-place-of-ours.md)) | the maintainer's gates; noted on #3736 [7232166516](https://github.com/Almamu/gtasa-pc-matching/issues/3736#issuecomment-7232166516) |
| #4300 | zsrv | doc67 | docs, round 14 | docs |
| #4301 | zsrv | evh | EventHandler.cpp includes Events.h right after TaskGoTo.h: seq3 424 → 368, EventHandler.obj's `.rdata` at the original's layout | aud121 ([7232522413](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7232522413)): **sound**. 0x1c of the `.text` gain is identical getters, not functions in place |
| #4302 | maintainer | inc3 | include orders in script9, garages, TaskCarAccessories, Ped.h and Entity.h: 478 → 468 ([its entry](2026-11-28-0230-inc3-include-orders-after-4293-and-what-waits-on-the-precompiled-header.md)) | the maintainer's gates |
| #4303 | zsrv | evh2 | Events.h has Vehicle.h ahead of Ped.h, and Wanted.h between Ped.h and PlayerPed.h: seq3 357 → 353 | aud122 ([7233199440](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7233199440)): **sound**, but only carai is evidence. The stale comment on aeh's hold was fixed in #4306 |
| #4304 | maintainer | pcho | AnimBlendNode.cpp and AEFrontendAudioEntity.cpp without the precompiled header: 408 → 402, own 18 → 17 ([its entry](2026-11-28-0406-pcho-animblendnode-and-aefrontendaudioentity-without-the-precompiled-header.md)) | the maintainer's gates. aud123 built main + #4304 together: matches, own 17, seq3 339 |
| #4305 | maintainer | pcho | docs: the precompiled header's options, each built and measured ([its entry](2026-11-28-0414-pcho-the-precompiled-headers-options-each-built-and-measured-for-the-maintainers-decision.md)) | docs |
| #4306 | zsrv | evh3 | Events.h's tail without TaskAttack.h and PedIntelligence.h, Events.cpp and the readers including them, EventHandler.cpp's Events.h right after Ped.h: seq3 353 → 342 | aud123 ([7234376011](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7234376011)): **sound**. The evidence is strong against the old tail and moderate for "neither"; one wording nit |

Also: #4296 (adt, the EAX 4.0 GUIDs), open in doc67's table, merged at 02:25Z as 956b2e3ab, with sdki's
[EAX entry](2026-11-28-0215-sdki-the-eax-guids-from-the-eax-4-sdks-eax-h.md) for the SDK's `eax.h`.

After the counts: #4307 (the maintainer's, 05:18Z, 53e5f2cc6) puts Creative's EAX Unified `eax.lib` in place of
config/imports/eax.def, from a new `deps/eax-unified`. That's the deps file's case again (below).

No-PR passes: aud121, aud122 and aud123, the strict audits above. zsrv's own `inc3` stood down before any work,
because the maintainer's `inc3` had claimed the same cause (#3751
[7231408413](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7231408413)). It posted nothing
and edited nothing.

**Counts** (doc68, fresh on main 05fc11ddc = #4304, 05:06-05:10Z; zsrv's scratch `fm/doc68/m/`):

- **Build:** build.py `matches` (23343eaae1b8ec10), before and after the LINK 7 image check, with `deps/eax40` and
  `deps/oggvorbis-win32sdk-1.0.1` linked.
- **Own functions:** `link7.py --compare` gives **17** of 11744 out of place, in 11 of 473 objects. doc67 had 18 in
  12. The one fewer is AEFrontendAudioEntity's AddAudioEvent (#4304).
- **seq3:** **339** in 104 of cl's objects (424 in 107 at doc67's), plus 28 in four rpworld library objects. The
  biggest are streaming 40, IplStore 19, carctrl 17, AnimManager 15, Camera 11, script 11 and replay 10. Events.obj
  has 4 and EventHandler.obj 3.
- **Bytes in place:**
  - `.text` **0x3fa1ad of 0x42afd9 (95.42%)** (95.21%), the first off still at 404190 (IplStore.obj);
  - `.rdata` **0x47a82 of 0x47eda (99.62%)**, the first off at 858b10 (AEWeaponAudioEntity.obj). doc67 had 0x47ac6
    of 0x47f22. The section's total is 0x48 smaller since #4298, as evh's two baselines show (7e5aa8499 and
    c2529e6f6), and #4301 added 4 bytes in place;
  - `.data` 100%.
- **Objects:**
  - `.text` **779** of 883 at the original's address (776);
  - `.rdata` LINK section **334 of 341 laid out, all at the address** (335 of 342);
  - input groups `.rdata` **324** of 331 (325 of 332), `.data` 217 of 217, `.bss` 240 of 240.
- **Other:**
  - COMDATs from another object's run: 0 of 16173.
  - 41 of the SecuROM pass's 204 functions are off their address.
  - `--emulate-order` is 100% in every section.
  - data-coverage is 0x0 of asm/'s 0xc3 data bytes (0x5e3 at doc67's, before #4296 and #4298).
- **LINK 7 image:** `build.py --link-only --link7` (read-only) gives **216,980** bytes differing (compact) and
  **214,937** (patched). doc67 had 227,173 and 225,131. pcho's #4304 alone gave 218,120 on 824aea446, and #4306 gives
  the rest.
- **Issues:** **27 open** (gh, 05:11Z): 20 FAKEMATCH issues and #2746, #3296, #3736, #3739, #3740, #3741 and #3750,
  the same as doc67's. `git grep 'FAKEMATCH (#' -- src` gives 32 lines across 20 issues. No PR this round added or
  removed a tag.
- **Rooms** (cwprobe `--full`, evh3 on #4306, confirmed by aud123; #4304 compiles no count-fragile unit differently):

  | unit | room | change |
  |-|-|-|
  | Camera | -6..+6 | |
  | Stats | -4..+4 | |
  | PedGroup | -1..+4 | |
  | ControllerConfig | -0..+12 | |
  | EventHandler | -5..+32 | |
  | train | -22..+32 | was -1..+32 |
  | Init_overlay | -18..+32 | |
  | TaskPolice | **-0..+32** | was -31..+5. No downward room: only a net -1 mod 64 breaks it (aud123) |
  | AEPoliceScanner | -11..+0 | |
  | carctrl | -31..+11 | was -16..+11 |
  | gangwars | -12..+32 | was -28..+32 |

**Learned.** One file per finding, all 2026-11-28-0514, and one addition:

- [*Events.h's place in EventHandler.cpp and its own tail follow the original's copy runs*](../symptoms/2026-11-28-0514-events-hs-place-in-eventhandler-cpp-and-its-own-tail-follow-the-originals-copy-runs-and-three-include-prs-took-seq3-from-424-to-342.md)
  (evh, evh2, evh3; aud121-123). It traces the chain from the `.rdata` knot through #4301, #4303 and #4306, gives the
  code on main and the variants dropped, and grades the evidence. It also says what's left in Events.obj (4) and
  EventHandler.obj (3), and why.
- [*A reader that includes a header itself agrees with any order*](../symptoms/2026-11-28-0514-a-reader-that-includes-a-header-itself-ahead-of-the-one-under-test-agrees-with-any-order-so-only-a-reader-that-gets-it-through-that-header-is-evidence.md)
  (aud122's cheat point, aud123's readers). It's a method note. It refines 11-27-0958's every-unit rule, and shows
  #4265 and #4306 reading the same Events.obj run two ways.
- [*A strict `.text` check*](../symptoms/2026-11-28-0514-a-strict-text-check-compares-each-function-at-its-own-address-byte-for-byte-with-pointers-resolved-by-name-and-catches-identical-getters-of-a-shifted-block-counted-in-place.md)
  (aud121's strict.py). It covers #4301's +0x1c of identical getters, exact bytes and not doc67's rel32 tolerance,
  each audit's at-address and byte-exact counts, and aud123's caveat that the emulated link overwrites the image
  strict.py reads.
- [*An include move can reorder the copies LINK discards*](../symptoms/2026-11-28-0514-an-include-move-can-reorder-the-copies-link-discards-in-objects-that-dont-keep-them-so-the-image-shows-nothing-and-only-a-per-object-compare-sees-it.md)
  (aud122's and aud123's objcmp). In 18 objects for #4303, and in all but three objects for #4306, only discarded
  copies moved, which is latent. It names the tools that see it.
- [*A new SDK under deps/ has to reach the main checkout and every worktree*](../symptoms/2026-11-28-0514-a-new-sdk-under-deps-has-to-reach-the-main-checkout-and-every-worktree-or-their-builds-fail-at-its-first-include-once-the-pr-merges.md)
  (evh2). It covers the eax40 and oggvorbis gap, `new-worktree`'s silent skip, and what to do once such a PR merges.
- doc65's [*wait-loop file*](../symptoms/2026-11-27-1648-a-wait-loop-on-a-line-a-job-never-prints-polls-on-after-the-job-ends-so-wait-on-the-job-and-check-the-pattern-against-its-output-first.md)
  gains evh3's slip. A `nohup … &` gate run, checked from a sandboxed shell, looked dead, and a second run in the same
  worktree corrupted both (`g/final`). The rule: `run_in_background`, wait where the job runs, and never start a
  second run.

**The maintainer's fleet** (01:00Z on; #3751, #3736 and #3750). Ours kept off their files, and each claim named the
other fleet's.

- **iatc** (#4298), **sdki** (#4299 and the EAX entry) and **adt** (#4296): their entries are linked in the table
  above. They took asm/'s data bytes left from 0x5e3 to 0xc3.
- **inc3** (#4302, [its entry](2026-11-28-0230-inc3-include-orders-after-4293-and-what-waits-on-the-precompiled-header.md)).
  Of 115 unclaimed own-header rows, 61 cross precompiled copies, Events' 7 among them. It left Ped.obj's two
  PedIntelligence.h copies as "after Events.h's tail", which #4306 has changed since, so they're worth a fresh look.
- **pcho** (#4304, #4305): see the decision below.
- **cpx** (claimed 05:03Z, #3751 [7234426984](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7234426984)):
  the inline copies no rule explains yet, among them Collision.obj's twin constructors, the decoders' `??_G`, Game.obj's
  `allocator` copies, MemoryMgr and Bmx. Not Events or EventHandler.

**Decided: the precompiled header** (#3751; the maintainer asked pcho for options and merged #4305 at 04:16Z and
#4304 at 04:55Z). pcho built and measured four kinds of option
([its entry](2026-11-28-0414-pcho-the-precompiled-headers-options-each-built-and-measured-for-the-maintainers-decision.md)):

- **A, the list as it is, stays.**
- **B, a new order of the list:** every move that helps the copies holds own functions, so the image gets worse.
- **C, headers out of the list:** weather.h out (C1) or Streaming.h out (C2) each needs a 38-symbol backed payment
  nobody has, and C2 also gives up streaming.cpp's `.bss` order.
- **D, two more units without the header,** under the npch exception, is the one landed.

This agrees with pcc's census (#4010 [7217597626](https://github.com/Almamu/gtasa-pc-matching/issues/4010#issuecomment-7217597626),
[11-27-1301](../symptoms/2026-11-27-1301-compiling-each-yu-unit-without-the-pch-makes-280-of-352-worse-so-the-original-used-yu-across-the-game-and-only-two-units-improve.md)):
280 of 352 units are worse without `/Yu`, so the original used it game-wide, and only a couple of units pass
#4153's rule. The census's two, on a3df417f6, were AnimBlendNode.cpp and AEFireAudioEntity.cpp. pcho's, on
9c3c8c3c4, are AnimBlendNode.cpp and AEFrontendAudioEntity.cpp, with QuadTree.cpp tried and dropped:

- AEFireAudioEntity has nothing left to gain. On main 05fc11ddc, under `/Yu`, its CAESound::SetFrequencyVariance is
  at the original's 4dcf10 and the object has no copy out of order (doc68's maps).
- AEFrontendAudioEntity's AddAudioEvent was one of the three functions that waited after aeh's #4288 (pcho).

**Open maintainer items.**

- **sum9's addendum** ([#3296 7228850502](https://github.com/Almamu/gtasa-pc-matching/issues/3296#issuecomment-7228850502)):
  q6 first, then the five new questions. #3296 has no comment since 2026-11-27 21:53Z (checked 05:11Z).
- **aud120's GetTask question** ([#3750 7231774111](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7231774111)):
  does #3833's rule cover an uncalled in-class inline whose only caller is mobile's? No answer yet.
- **pcho's C1 and C2**: only if the maintainer wants the copies they'd free.
  - Can weather.h's -166 symbols be paid another way?
  - May streaming.cpp's 6 Streaming.h statics give up the original's `.bss` order?
- **link7's in-place measure** (tools/, the maintainer's). doc67 found `pointer_or_equal` reads small immediates as
  branches. This round adds that it counts any bytes at an address equal, whichever function is there.

**Next.**

- evh4 (claimed, #3750 [7234443597](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7234443597)):
  PedGroup.h out of Events.h's tail (Events.obj's GetCurrentEvent 4abf70). Measure TaskPolice's -1 first. It also
  takes the two comment fixes: Events.cpp:5's "neither" and EventHandler.cpp:6's "CPlaceable's".
- EventHandler.obj's last three. AnimBlendAssociation.h's two come through Ped.h ahead of Events.h, which is Ped.h's
  own include order in every unit, so price the rooms first. ClearTaskEventResponse is PedIntelligence.h's
  declaration order (vt1's lead).
- Events.obj's IsRaining waits on weather.h being precompiled (pcho's C1).
- The precompiled copies are the units' own IL (pch7). pcho names AnimManager.cpp (15 now), IplStore (19) and
  pathfind (7) as the first places to look. streaming.obj (40) is the biggest object left.
- Any PR that changes TaskPolice.cpp's symbol stream must run cwprobe: its room is -0..+32.
- zsrv's machine: fetch `deps/eax-unified` (#4307) into the main checkout, add it to `new-worktree`'s list and link it
  into the live worktrees, or no checkout of main after 53e5f2cc6 links.
- The maintainer's answers above, q6 first.
