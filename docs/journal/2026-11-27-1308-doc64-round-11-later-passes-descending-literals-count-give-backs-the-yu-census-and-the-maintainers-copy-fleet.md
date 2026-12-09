# 2026-11-27: doc64, round 11: later passes, descending literals, count give-backs, the `/Yu` census and the maintainer's copy fleet

**Done.** Docs for round 11 after doc63
([its entry](2026-11-27-1009-doc63-round-10-link-7s-order-inline-copies-includes-templates-dwarf-declarations-and-rdata.md)),
and alongside the maintainer's fleet's own write-ups, which this doesn't repeat (below). Five symptom files and this
entry; two of doc63's files got update notes. Every PR below is merged, all with the same bytes (build.py `matches`,
23343eaae1b8ec10).

| PR | pass | what | audit |
|-|-|-|-|
| #4246 | aud104 | only ComputeEffectForwardDir after IsApproachable; its three siblings back at their DWARF place (libGTASA's PedAttractor.cpp:1721-1733), the same copies. It's aud104's fix from its audit of #4241 and #4242 (both **pass**; #4242's four units all backed) | aud106: **passes**, one swap is the minimum (full DWARF order puts IsApproachable in pass 1, own +1) |
| #4247 | cm9 | MovieTool.h's and data-left.md's notes on 8cd4d0 after #4235. Comment-only. It's cm9's fix from its audit of #4235 (**pass**: the bytes at 8cd4d0, Main.obj's only non-COMDAT `.data`, the LINK 7 map, the #3299 name) | (the audit's fix) |
| #4248 | cp5 | CTaskComplexSeekEntity's ten in-class accessors in libGTASA's DWARF order (libGTASA's TaskSeekEntity.h:208-238): seq3 923 → 921. cp5 yielded Pool.h to the maintainer's cpo, and found Store.h backed but blocked by PedGroup's window | aud106: **passes**, every subprogram DIE on armv7 and arm64; 661d70-661db0 disassembled is declaration order |
| #4249 | cpo (the maintainer's) | CPool's GetIsFree and GetReference ahead of SetIsFree and SetReference, and the census of LINK 7's copies by cause | the maintainer's gates |
| #4250 | pchc (the maintainer's) | docs: 209 of cpo's 310 "own-place" copies follow 16-byte stubs at header places; the precompiled copies' bounds | docs |
| #4251 | pgp | Store.h's ForAllItemsUsed after the class (+3) and Events.h's last six GetEventPriority bodies at their DWARF slots (+6), paid by giving back #3528's queue declarations (-10): seq3 921 → 907 | aud107: **passes**; two points for the maintainer (the removals' caveat, the room trade) and a "(mod 64)" nit in the new Events.h comment |
| #4252 | lp1 | the later-pass model; seven Task `.cpp`s' definitions and four Task headers' classes in libGTASA's DWARF order: seq3 866 → 826, `.text` 90.43% → 90.94% | aud108: **sound**; refines the vtable anchor (an out-of-line destructor ahead of its constructor), bisects TaskAttack's room move to TaskAttack.h, one comment nit |

No-PR passes this round: aud105 (audit of #4244, **sound**, found pay4; #3750 7216609346), pcc (the `/Yu` census;
#4010 7217597626, #3750 7217601287) and aew (AEWeather's `.rdata`; #3736 7218256296). vt1 (vtable groups, #3750
7216788339) is still running and has yielded script8.cpp and ModelInfo.cpp's include lines to the maintainer's inc
(7217925950, 7218144166).

**Counts** (doc64, fresh on main f5373deff = #4254, 12:57-13:00Z): build.py `matches` (23343eaae1b8ec10).
`link7.py --compare`: **18** of 11736 own functions out of place, in 12 of 473 objects (18 at doc63's entry). seq3 over
the real and `--emulate-order` maps: **809** in 150 of cl's objects (986 in 159 at doc63's entry), plus 28 in four
rpworld library objects. Bytes in place: `.text` **0x3cad4a of 0x42afd9 (90.99%)**, the first off at 404190
(IplStore.obj); `.rdata` **0x40e78 of 0x47f22 (90.21%)**, the first off at 858b10 (AEWeaponAudioEntity.obj); `.data`
100%. Objects: `.text` **730** of 883 at the original's address (721 at doc63's entry), `.rdata` 322 of 342 laid out
and 281 at the address, input groups `.rdata` 313 of 332, `.data` 216 of 217, `.bss` 240 of 240. COMDATs from another
object's run 0 of 16173. 65 of the SecuROM pass's 204 functions are off their address. `--emulate-order` is 100% in
every section. data-coverage: asm/ holds 0x5e3 data bytes, 0x0 of them defined by compiled sections. The maintainer's
seq2 (cpo's census count) isn't in the repo, so this entry doesn't run it: its last figures are tpl's, 1,126 → 1,109 on
#4254, with the LINK 7 image at 469,185 / 465,494 bytes differing (compact / patched). Issues: **26 open** (gh, 13:00Z):
19 FAKEMATCH issues (the 18 and #4255, the maintainer's, 12:30Z) and #2746, #3296, #3736, #3739, #3740, #3741, #3750.
`git grep 'FAKEMATCH (#' -- src` gives 30 lines across 18 issues, as #4255's tag hasn't landed. Measurements: zsrv's
scratch `fm/doc64/m/` (real.txt, emu.txt, both maps, seq3.txt, datacov.txt, times).

**Learned.** One file per finding, all 2026-11-27-1301:

- [*Later passes walk held items in definition order*](../symptoms/2026-11-27-1301-cl-13s-later-passes-walk-held-items-in-definition-order-so-a-later-passs-clone-run-gives-the-headers-class-order-and-a-held-g-gives-its-constructors-place.md)
  (lp1, aud108): a held Clone at its body's place, `??_G`/`??_E` at the first vtable-storing function's place, which
  can be an out-of-line destructor; a later pass's Clone run gives the header's class order, a `??_E` among held
  functions its constructor's definition place. doc63's implicit-members file got an update note, with aud105's
  refinement of cp4's v13 (an in-class virtual destructor puts the out-of-class body after `??_G` and `??1`).
- [*Descending literal order inside a function*](../symptoms/2026-11-27-1301-inside-one-function-cl-13-writes-its-new-literals-in-descending-order-of-first-reference-so-aeweathers-rdata-is-function-order-not-literal-order.md)
  (aew): 5,769 of 5,775 pairs; the six exceptions are shared with file-scope tables; rdl's class (f) is function order;
  Android's switch isn't PC's form; AEWeather and EventHandler only together (99.34%). doc63's `.rdata` file got an
  update note saying which parts it corrects.
- [*Count payments: give back earlier payments first*](../symptoms/2026-11-27-1301-pay-a-count-window-by-giving-back-an-earlier-prs-payment-declarations-first-price-with-il-dump-and-measure-the-room-the-trade-spends.md)
  (aud105, pgp, aud107): pay4 and `ms_iQueueSize`, il-dump's +3 against symcount's +2, PedAttractor's -91 (a whole
  `CPool<CPedAttractor>`), and the `/Yu` room the trade spent.
- [*The `/Yu` census*](../symptoms/2026-11-27-1301-compiling-each-yu-unit-without-the-pch-makes-280-of-352-worse-so-the-original-used-yu-across-the-game-and-only-two-units-improve.md)
  (pcc): 358 units, 280 of the 352 that compile worse without the `.pch`, the two improvers, why `.bss` grows, pchm2's
  ruling quoted exactly.
- [*A `pgrep -f` wait loop never ends*](../symptoms/2026-11-27-1301-a-pgrep-f-wait-loop-never-ends-as-it-matches-its-own-shells-command-line-so-wait-on-a-captured-pid.md)
  (pcc's and pgp's stuck waits): wait on a captured PID.
- Members defined after a class template (cp5, aud106) need no file of their own: tpl's
  [11-27-1530](../symptoms/2026-11-27-1530-cl-13-writes-a-class-templates-copies-in-rounds-each-rounds-in-class-bodies-ahead-of-its-after-class-bodies-so-where-a-body-is-decides-its-place.md)
  states the rule as rounds with an in-class and an after-class phase, which covers cp5's "after-class members after
  every instance's in-class members" (Store.h's ForAllItemsUsed, CPool's GetSlot) and aud106's confirmation on the
  real cl 13 (t1-t3: in each instance's first-use order, inline or not, wherever declared). aud104 re-derived T2-T4
  (`sizeof` counts as a complete-type need), and its `.rdata` detail (under `/Yu` a read precompiled constant comes
  after the unit's own, an unread one isn't written) is
  [11-26-1438](../symptoms/2026-11-26-1438-under-yu-a-units-own-static-consts-come-out-in-definition-order-and-precompiled-ones-after-them-in-reverse-of-first-reference.md)'s.

**The maintainer's fleet** (11:04Z on, #3750): the census and the copy causes are the maintainer's agents', and ours
keep off their files (Pool.h, `<std>`, include lines, precompiled.h).

- **cpo**: [its entry](2026-11-27-1140-cpo-census-of-link-7s-inline-copies-and-cpools-readers-ahead-of-its-setters.md),
  [#4249](https://github.com/Almamu/gtasa-pc-matching/pull/4249), [census](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7216644711).
  1,167 of LINK's 5,096 kept copies out of order on cbc20fef2 (seq2, each counted in the object LINK takes it from;
  our seq3 counts another way, so report both), by cause; Pool.h's readers first: 1,167 → 1,128.
- **pchc**: [its entry](2026-11-27-1143-pchc-the-copies-that-follow-own-functions-are-stubs-at-header-places-and-the-precompiled-copies-bounds.md),
  [#4250](https://github.com/Almamu/gtasa-pc-matching/pull/4250). 209 of cpo's 310 follow 16-byte stubs at header
  inlines' places; the precompiled copies' bounds don't meet. pcc's census (above) is the `/Yu` half of the same
  question.
- **stb**: [its entry](2026-11-27-1331-stb-the-stubs-header-inlines-named-from-the-dwarf-and-their-uses-for-the-maintainer.md),
  [#4253](https://github.com/Almamu/gtasa-pc-matching/pull/4253). Four stubs named from the DWARF (IsThreat,
  ClearDecisions, GetDebugTimer, likely CreateTagPipeline), none with a backed use. The maintainer then ruled on
  ClearDecisions: a FAKEMATCH call with a cleanup issue,
  [#4255](https://github.com/Almamu/gtasa-pc-matching/issues/4255) (12:30Z).
- **tpl**: [its entry](2026-11-27-1530-tpl-cl-13s-template-rounds-and-cpools-flush-after-the-class.md),
  [#4254](https://github.com/Almamu/gtasa-pc-matching/pull/4254). The round rule; Flush after the class (+1
  everywhere): 1,126 → 1,109. The whole DWARF Pool.h layout needs a +34 (or -30) backed payment.
- **inc**: include lines in about 30 units, seq2 1,126 → 988 so far, own 18, `matches`; script8.obj 27 → 1
  ([7217928995](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7217928995)), and include-only
  moves in some of lp1's Task `.cpp`s ([7218235806](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7218235806)).
  No PR yet.
- **std** (claimed 12:39Z, [7218517836](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7218517836)):
  the `<std>` copies (AEUserRadioTrackManager first) and the 43 implicit-member copies.

**Decided.** pay4's kind of give-back (an earlier PR's payment declarations PC has nothing of) is now the first
place to look for a count payment, under the 2026-11-23 rule, with aud107's caveat stated in the file. #4251's room
trade was taken (14 copies for 3 symbols of upward room in every `/Yu` unit): aud107 accepts it and flags it for the
maintainer. No FAKEMATCH tag was added or removed by our PRs this round; #4255 (the maintainer's) is new.

**Open maintainer questions.** The #3296 table of doc63's entry stands: #3296 has no new comment since doc63 checked it
at 10:09Z (checked again 13:00Z), so sum6 1(b), 2, 3, 5, 6 and 7, sum7 B1-B4 and aud103's are still open. New this round:

| from | question | status |
|-|-|-|
| stb 1 | IsThreat's call in ScanForVehicleThreatEvents and GetDebugTimer's in CTheScripts::Process rest on DWARF locals with no location: backed uses, or FAKEMATCH under a cleanup issue? | open (the #4255 ruling covers ClearDecisions only) |
| stb 2 | ClearDecisions has no use in any text | **answered**: a FAKEMATCH call, #4255 |
| aud107 1 | the six give-backs move our Events.h away from the DWARF-proven original: do DWARF-proven declarations stay? A yes brings them back at -10 in PedGroup.cpp | open |
| aud107 3 | #4251's room trade: `/Yu` units' upward room is now Stats +1, Camera +2, TaskAttack +2 | open, accepted by the audit |
| pcc | AnimBlendNode.cpp and AEFireAudioEntity.cpp pass #4153's rule (seq3 923 → 920, objects 722 → 723): add them to `NO_PCH_UNITS`? | open (tools/build.py is the maintainer's) |

**Next.**

- vt1's vtable groups (running), lp2's TaskGoTo.h, TaskCar.h and TaskGangs.h class order (claimed 12:33Z, #3750
  7218385936), and audits of whatever they and inc land. Measure seq3 against inc's include order once it merges.
- lp1's leftovers: TaskCollisionResponse's four (TaskAnims.h's HitFromBehind/HitWall `??_E` and `??1` after
  TaskCollisionResponse.h's Clones) and TaskAnims' `~CTaskComplexPlayHandSignalAnim`, held in the original only.
- A comment touch-up PR: #4252's header comments cite each class's first member line, not its `DW_AT_decl_line`
  (aud108), and #4251's Events.h comment lost "(mod 64)" (aud107).
- Count room: a backed -3 for the `/Yu` stream that leaves PedGroup and train whole; measure Stats, Camera and
  TaskAttack before any change in the precompiled stream. PedAttractor's new/delete stays blocked (-91).
- `.rdata`: AEWeather and EventHandler only together, and both are function order (AddAudioEvent behind
  UpdateParameters, LeaderExitedCarAsDriver's constructor copy ahead of the five task constructors). AddAudioEvent's
  is the original's own hold with no lever, so this waits for one.
- cp5's open one: `New(int)` ahead of `New()` in Ped, Object, Vehicle and PedIntelligence goes against the DWARF's
  declaration and definition lines; check it against tpl's rounds.
- pcc's copy leads for pchc's question: AnimManager (seq3 15 → 5 without `/Yu`), IplStore (29 → 20), carctrl (24 →
  20), with the bytes different.
- The maintainer's answers to the questions above.
