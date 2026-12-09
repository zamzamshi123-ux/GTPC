# 2026-11-28: doc67, round 14: `inline` spelling by symbol binding, header bodies as count room, PR pairs and the `.rdata` knot undone

**Done.** Docs for round 14, after doc66's
[round 13](2026-11-27-2137-doc66-round-13-header-bodies-to-their-cpp-class-end-declarations-accessor-copies-implicit-members-and-the-precompiled-order.md).
The maintainer's fleet wrote its own entries, and this one doesn't repeat them (see below). This round adds five
symptom files, two additions to earlier ones, and this entry. Every merged PR below has the same bytes (build.py
`matches`, 23343eaae1b8ec10). Copy counts are seq3 for zsrv's PRs and the maintainer's own figure for theirs.

| PR | fleet | pass | what | audit |
|-|-|-|-|-|
| #4284 | maintainer | dat | `link7.py --compare` leaves out names the reference has only as another's: `.rdata` 323 of 332, `.data` 217 of 217 | the maintainer's gates |
| #4285 | zsrv | aud117 | #4282's four definitions without `inline`, as libGTASA's `T` symbols say | aud117 *is* the audit of #4282 (#3750 7228300570): **sound** in what and where, the spelling fixed here |
| #4286 | maintainer | aeh | docs: the audio headers out of the `.pch`, and EventHandler's `.rdata` shift | docs |
| #4287 | zsrv | doc66 | docs, round 13 | docs |
| #4288 | maintainer | aeh | the audio headers out of the precompiled header, Events.h's Object.h ahead of Wanted.h, paid by Pool.h's DWARF layout: 546 → 492 | the maintainer's gates. `.rdata` in place fell 90.25% → 75.50%, the knot's right first half |
| #4289 | zsrv | hdm | StopBopping, CPedStuckChecker() and ClearJoyInfo to their `.cpp`, plain | aud119 (7229829803): moves **sound**, but with #4288 PedGroup 5f8180 broke. **Closed**, superseded by #4290 |
| #4290 | zsrv | aud119 | #4289 on main after #4288, the constructor kept in PedIntelligence.h: seq3 438 → 436 | the audit's fix. Gates on cab4ae61a, `count-windows` 19 of 19 at 0 |
| #4291 | maintainer | | #4278: InitialiseFog's call untagged, with a note that its place is unprovable; closes #4278 | the maintainer's |
| #4292 | zsrv | inl | PedAttractor.cpp's ten definitions and RenderAndEmptyRenderBuffer without `inline` | no separate audit. Gates: LINK 7 maps identical but for 11 flags |
| #4293 | maintainer | cpo3 | census after #4288, and VehicleModelInfo.h out of Vehicle.h: 490 → 477 | the maintainer's gates. Init_overlay 5bd830's room went to -18..+32 |
| #4294 | zsrv | ehs2 | the 4b8760 stub is CTaskSimpleDead::GetMaxBloodPoolRadius: `.rdata` 75.50% → 99.62%, seq3 +1 | aud120 (7231774111): **sound**, with one wrong comment, fixed by #4297 |
| #4295 | zsrv | inl2 | TaskCar.cpp's AbortIK, GetPedsBopInfo, IsBopping and UpdateBopping without `inline` | no separate audit. Gates: maps identical but for 4 flags. The sweep is done |
| #4296 | maintainer | adt | the EAX 4.0 SDK's 22 GUIDs written out in AEAudioChannel.cpp; data-coverage 0x5e3 → 0x483 | **open** ("your call", as GUID_NULL was) |
| #4297 | zsrv | aud120 | GetTask's comment states libGTASA's in-class inline body | the audit's fix, comment only, LINK 7 identical to main; merged at 01:52Z as c2529e6f6, after the counts below |

No-PR passes: cmb (the combined queue on f8eceb298 + #4292 gave 5dbcad871's tree, so there was nothing to combine)
and sum9 (#3296's addendum).

**Counts** (doc67, fresh on main 7e5aa8499 = #4295, 01:46-01:50Z; zsrv's scratch `fm/doc67/m/`):

- **Build:** build.py `matches` (23343eaae1b8ec10), before and after the LINK 7 image check.
- **Own functions:** `link7.py --compare` gives **18** of 11744 out of place, in 12 of 473 objects. doc66 had 18 of
  11724. The 20 more are the 19 definitions no longer `inline`, #4290's two bodies, and less the stub #4294 made a
  copy.
- **seq3:** **424** in 107 of cl's objects (477 in 121 at doc66's), plus 28 in four rpworld library objects.
- **Bytes in place:**
  - `.text` **0x3f7d48 of 0x42afd9 (95.21%)** (94.73%), the first off still at 404190 (IplStore.obj);
  - `.rdata` **0x47ac6 of 0x47f22 (99.62%)** (90.25%; 75.50% between #4288 and #4294), the first off at 858b10;
  - `.data` 100%.
- **Objects:**
  - `.text` **776** of 883 at the original's address (762);
  - `.rdata` LINK section **335 of 342 laid out, all 335 at the address** (332 and 290);
  - input groups `.rdata` **325** of 332 (323), `.data` 217 of 217, `.bss` 240 of 240.
- **Other:** COMDATs from another object's run 0 of 16173. 41 of the SecuROM pass's 204 functions are off their
  address (43). `--emulate-order` is 100% in every section. data-coverage is 0x0 of asm/'s 0x5e3 data bytes.
- **LINK 7 image:** `build.py --link-only --link7` (read-only) gives **227,173** bytes differing (compact) and 225,131
  (patched). doc66 had 281,117 and 277,426. It went up to 328,977 with #4288 (aeh's figure) and came back with #4294.
- **Issues:** **27 open** (gh, 01:47Z): 20 FAKEMATCH issues (doc66's 21, less #4278, which #4291 closed) and #2746,
  #3296, #3736, #3739, #3740, #3741 and #3750. `git grep 'FAKEMATCH (#' -- src` gives 32 lines across 20 issues
  (33 across 21).
- **Rooms** (aud120 on adc777a40; #4295 leaves cwprobe as it was):

  | unit | room |
  |-|-|
  | Camera | -6..+6 |
  | Stats | -4..+4 |
  | PedGroup | -1..+4 |
  | ControllerConfig | -0..+12 |
  | EventHandler | -5..+32 |
  | train | -1..+32 |
  | Init_overlay | -18..+32 |
  | TaskPolice | -31..+5 |
  | AEPoliceScanner | -11..+0 |
  | carctrl | -16..+11 |

**Learned.** One file per finding, all 2026-11-28-0151, and two additions:

- [*libGTASA's symbol binding decides a `.cpp` definition's `inline` spelling*](../symptoms/2026-11-28-0151-libgtasas-symbol-binding-decides-a-cpp-definitions-inline-spelling-a-strong-t-symbol-is-a-plain-definition-and-a-weak-w-one-an-inline.md)
  (aud117, inl, inl2). A `T` symbol means a plain definition and a `W` one an inline. cl 13 can't tell the two apart.
  The file has the 19 definitions changed in #4285, #4292 and #4295, and the 22 kept, with why.
- [*A header body moved to its `.cpp` frees count room and shifts it between units*](../symptoms/2026-11-28-0151-a-header-body-moved-to-its-cpp-takes-its-symbols-from-every-reader-so-each-move-frees-count-room-and-shifts-it-between-units.md)
  (hdm, aud119). It has hdm's priced table: each move is -2 in its readers. Camera gains +4 and train keeps one
  hole. GetHeight, ReduceVehicleDamage and CPedStuckChecker() are blocked.
- [*Two PRs that each pass can break a count window together*](../symptoms/2026-11-28-0151-two-prs-that-each-pass-can-break-a-count-window-together-so-predict-the-pair-from-one-prs-shift-and-the-others-map.md)
  (aud119, cmb): #4289 with #4288 at PedGroup 5f8180. aud119's `predict.py` named it ahead of the build, and cmb
  checks the combined queue. It cites the data-PR case of 11-21-0120.
- [*EventHandler's and AEWeather's `.rdata` knot came undone in two steps*](../symptoms/2026-11-28-0151-eventhandlers-and-aeweathers-rdata-knot-came-undone-in-two-steps-and-the-right-first-step-dropped-main-to-75-percent.md)
  (rdl, ehs, aeh, ehs2, aud120). It has the timeline, 0x3f100002 = 0x3f400001², and the GetTask payment, which is the
  DWARF's own in-class body. The 4-byte vtable is what's left.
- [*link7's `.text` in place can count a `mov eax, imm; ret` with another immediate as equal*](../symptoms/2026-11-28-0151-link7s-text-in-place-can-count-a-mov-eax-imm-ret-with-another-immediate-as-equal-as-both-immediates-read-as-branches-into-the-image.md)
  (aud120). #4294's `.text` -6 was `pointer_or_equal`'s rel32 tolerance.
- doc64's [*pgrep -f wait loop*](../symptoms/2026-11-27-1301-a-pgrep-f-wait-loop-never-ends-as-it-matches-its-own-shells-command-line-so-wait-on-a-captured-pid.md)
  gains the kill side. cmb's kill on a `cwprobe.py --repo` pattern took ehs2's cwprobe, so kill only PIDs you
  captured.
- doc65's [*knot file*](../symptoms/2026-11-27-1648-a-stubs-identity-and-use-can-come-from-both-binaries-literals-and-eventhandlers-4b8760-is-getmaxbloodpoolradius-held-by-a-three-part-rdata-knot.md)
  gains a resolution note pointing to the new file.

**The maintainer's fleet** (21:00Z on; #3751 and #3736). Ours kept off their files, and each claim named the other
fleet's.

- **dat**: [its entry](2026-11-27-2043-dat-link-7s-data-side-every-object-left-follows-code-order-but-radars-pch-knot.md)
  (#4284). Every `.rdata` object left follows code order, except Radar's precompiled block.
- **aeh**: [its entry](2026-11-27-2330-aeh-the-audio-headers-out-of-the-precompiled-header-paid-by-pool-hs-dwarf-layout.md)
  (#4286), then #4288 landed the layout, and the maintainer's note to ehs (#3751 7228618053) named
  EventHandler.cpp's literal.
- **cpo3**: [its entry](2026-11-28-0011-cpo3-census-after-the-audio-layout-and-vehiclemodelinfo-h-out-of-vehicle-h.md)
  (#4293), the census by holder. EventHandler.obj's 91 copies were ehs2's and are free now.
- **adt** (#4296, open), **iatc** (#4298, merged at 01:47Z as d4532ff01; the counts are on its parent) and **inc3** (#3751 7231408413, claimed:
  include-order copies in script9, garages and TaskCarAccessories, not EventHandler.cpp or Events.h).

**Decided.** The rule for the header-to-`.cpp` lever and for any out-of-class `.cpp` definition is now libGTASA's
binding: `T` is plain, `W` is inline, and no symbol leaves it as it is. #4285, #4292 and #4295 applied it. No FAKEMATCH
tag was added by our PRs this round. #4291 (the maintainer's) removed #4278's.

**Open maintainer items.**

- **sum9's addendum** ([#3296 7228850502](https://github.com/Almamu/gtasa-pc-matching/issues/3296#issuecomment-7228850502)):
  - q6 (and B1) is load-bearing for #4232's, #4251's and #4274's payments. hdm's +4 in Camera covers none of them.
  - five new questions: precompiled.h naming closure headers, Collision's config/matched rename, functions.csv's
    53ee00 label, the class-end form, and #4255/#4262 as proved-blocked (with #4278 the same shape).
  - Everything from doc66's list is still open. #3296 has no comment since (checked 01:47Z).
- **aud120's GetTask question** ([#3750 7231774111](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7231774111)):
  - The question: does #3833's "a member libGTASA *defines* that PC lacks is mobile's addition" cover an uncalled
    in-class inline whose only caller is mobile's?
  - #4294 keeps it as the count payment, which is no longer needed for the bytes. Without it, train is at -31..+1.
  - #4297 (merged) fixed its comment either way.
- **New this round:** link7's `pointer_or_equal` reads small immediates as branches, so `.text` in place can count a
  getter with another constant as equal. tools/ is the maintainer's.
- The maintainer's fleet's own: cpo3's precompiled-header bounds and Init_overlay's +18 (#3751), and adt's EAX GUIDs
  (#4296).

**Next.**

- EventHandler.cpp's Events.h earlier (ehs2's lead, an include-order line kind): the knot's last 4 bytes, seq3's +1
  and the run of copies around 4b8760. It's free now, and inc3's claim leaves it out.
- aud120's lead: libGTASA's rows at 3999 fit only a standalone `if (fRangeSqr < ...)`, a nested condition, untested
  under cl 13.
- Count room: Camera has -6..+6. Try the smallest backed restores sum9's table prices once q6 is answered.
  CPedStuckChecker() moves when PedGroup has -2 to spare (it has -1).
- cpo3's unclaimed causes (streaming.obj's 26, carctrl's 11, Ped.obj's audio copies). Most wait on the precompiled
  header.
- The maintainer's answers above, q6 first.
