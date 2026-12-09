# 2026-11-27: doc65, round 12: DWARF definition order, vtable anchors, overload slots, the payment menu and EventHandler's stub knot

**Done.** Docs for round 12 after doc64
([its entry](2026-11-27-1308-doc64-round-11-later-passes-descending-literals-count-give-backs-the-yu-census-and-the-maintainers-copy-fleet.md)),
alongside the maintainer's fleet's own entries, which this doesn't repeat (below). Eight symptom files and this entry.
Every PR below is merged with the same bytes (build.py `matches`, 23343eaae1b8ec10). #4255, #4262 and #4269 are issues,
not PRs. Copy counts are seq3 for zsrv's PRs and cpo's seq2 for the maintainer's; the two count differently.

| PR | fleet | pass | what | audit |
|-|-|-|-|-|
| #4253 | maintainer | stb | docs: four stubs named from the DWARF (IsThreat, ClearDecisions, GetDebugTimer, likely CreateTagPipeline) | docs |
| #4254 | maintainer | tpl | CPool's Flush after the class (libGTASA's Pool.h:249), the template round rule: seq2 1,126 → 1,109 | the maintainer's gates; aud107 measured its +1 in every `/Yu` room (Stats -8..+0) |
| #4256 | maintainer | inc | include lines in 43 units and Ped.h's duplicate PedIK.h: seq2 1,041 → 876, `.text` 90.99% → 91.98% | the maintainer's gates; bank: it moved TaskPolice's hole (+53 → +8) and Camera 518500's, with no symbol added |
| #4257 | zsrv | doc64 | docs, round 11 | docs |
| #4258 | maintainer | stb | PedIntelligence's two stubs as IsThreat and ClearDecisions (FAKEMATCH #4255 for the call), paid with three PC-absent declarations: seq2 1,058 → 956 | the maintainer's gates; vt1 put a one-step room shift down to it (main not measured alone) |
| #4259 | maintainer | std | the `<std>` copies are misnamed identical copies; six units' held functions at Android's places: seq2 876 → 833 | the maintainer's gates |
| #4260 | zsrv | lp2 | TaskGoTo.h, TaskCar.h, TaskGangs.h classes in libGTASA's DWARF order: seq3 643 → 630 | aud109: **passes** (DWARF = the original's Clone runs = Android, not copied from PC) |
| #4261 | zsrv | vt1 | EventHandler.cpp's include list in the original's vtable-group block order, Events.h kept last: seq3 the same, 27 → 19 runs | aud109: **passes**, with the claim-overlap lesson; vt1's anchor rule confirmed with controls s2-s4 |
| #4263 | maintainer | hld | functions the original held, at libGTASA's places (Vehicle, Object, setpieces, fxEmitter, TexturePool, BugstarInterface): seq2 717 → 694 | the maintainer's gates |
| #4264 | maintainer | stb2 | Frontend's 572d90 stub as CMousePointerStateHelper::Init (FAKEMATCH #4262), CopPed.cpp in DWARF order: seq2 730 → 720 | the maintainer's gates |
| #4265 | maintainer | inc | Events.h includes PedIntelligence.h and TaskAttack.h after its classes: seq2 684 → 665 | the maintainer's gates; rst (7223077709): EventHandler.obj isn't worse, cpo2's "66 → 90" was a stale kit file |
| #4266 | zsrv | hld | 11 units' definitions in libGTASA's DWARF order: seq3 588 → 576, `.text` 92.48% → 94.06% | aud110: **sound** (136 definitions, armv7 = arm64, no earlier order served a window or tag); two stale comments |
| #4267 | zsrv | sml | 8 headers' declarations at their DWARF places inside their classes, CPathNode ahead of CCarPathLink: seq3 557 → 538 | aud111: **clean** (704 objects' vtables and 583 LINK 7 vtables slot for slot unchanged); one `--nonmatching` tool race |
| #4268 | maintainer | cpo2 | census of the 694 by today's rules; CMissionCleanup's constructor, `~CAEAudioHardware` in its class, PedAttractor's twins: seq2 648 → 643 | the maintainer's gates |
| #4270 | zsrv | cm10 | comment-only: aud110's two stale comments, #4265's EventHandler.cpp note, #4252's header `:NNN` as class DIE lines | cm10's gates; doc65 spot-checked the text on main (TaskAttack.h:25-27, TaskJumpFall.h:199-200, Ped.cpp:122-126, Collision.cpp:2062-2063), DWARF lines not re-extracted |

No-PR passes this round: bank (the payment menu, #3750 7220478178), cen5 (the census by cause and owner, #3750
7220570932) and ehs (EventHandler's 4b8760, #3750 7221466246). aud107's verdict on #4251 and aud108's on #4252 are in
doc64's table. After the counts below, zsrv's pco #4271 (precompiled.h names
Quaternion.h after color.h; seq3 534 → 527) merged at 16:49Z, with aud112's audit (7223605317) still running.

**Counts** (doc65, fresh on main dba78dd4c = #4270, 16:44-16:46Z): build.py `matches` (23343eaae1b8ec10).
`link7.py --compare`: **18** of 11733 own functions out of place, in 12 of 473 objects (18 of 11736 at doc64's entry;
the three stubs #4258 and #4264 turned into header inlines are gone from the count). seq3 over the real and
`--emulate-order` maps: **534** in 129 of cl's objects (809 in 150 at doc64's), plus 28 in four rpworld library
objects. Bytes in place: `.text` **0x3ec539 of 0x42afd9 (94.13%)** (90.99%), the first off still at 404190
(IplStore.obj); `.rdata` **0x40ee4 of 0x47f22 (90.25%)** (90.21%), the first off still at 858b10
(AEWeaponAudioEntity.obj); `.data` 100%. Objects: `.text` **751** of 883 at the original's address (730), `.rdata` 328
of 342 laid out and 286 at the address (281), input groups `.rdata` 319 of 332, `.data` 216 of 217, `.bss` 240 of
240. COMDATs from another object's run 0 of 16173. 43 of the SecuROM pass's 204 functions are off their address (65).
`--emulate-order` is 100% in every section. data-coverage: 0x0 of asm/'s 0x5e3 data bytes defined by compiled
sections. The maintainer's last seq2 is cpo2's 643 (#4268, on 37fee43c1 with it), image 309,433 bytes differing
(compact). Issues: **28 open** (gh, 16:50Z): 21 FAKEMATCH issues (doc64's 19 with #4262 and #4269, both the
maintainer's) and #2746, #3296, #3736, #3739, #3740, #3741, #3750. `git grep 'FAKEMATCH (#' -- src` gives 32 lines
across 20 issues (#4269's tag isn't on main). Rooms: aud111's on b747ec54c stand (dba78dd4c is comment-only on top):
Camera -12..+0, Stats -8..+0, ControllerConfig -10..+2, PedGroup -4..+1, carctrl -20..+4, train -2..+32, TaskPolice
-31..+19, AEPedSpeech -8..+32, AEPoliceScanner -6..+6. Measurements: zsrv's scratch `fm/doc65/m/` (real.txt,
emu.txt, both maps, seq3.txt, datacov.txt, times).

**Learned.** One file per finding, all 2026-11-27-1648:

- [*A `.cpp` in the exe's emitted order holds other functions*](../symptoms/2026-11-27-1648-a-cpp-written-in-the-exes-emitted-order-makes-cl-13-hold-other-functions-than-the-original-so-put-its-definitions-in-libgtasas-dwarf-order.md)
  (hld, aud110): emission order makes nothing wait, DWARF order brings the original's holds back; Entity's
  SetModelIndexNoCreate; `.text` 92.48% → 94.06%; the units where it isn't `.cpp` order.
- [*A vtable group with an inline constructor is anchored where its class is declared*](../symptoms/2026-11-27-1648-a-vtable-group-with-an-inline-constructor-is-anchored-where-its-class-is-declared-so-no-cpp-construction-order-moves-it-only-include-order.md)
  (vt1, aud109's s1-s4): construction order and holds don't move it, an out-of-line constructor does; EventHandler's
  differences were header-block order.
- [*Overload sets at the first declaration's slot*](../symptoms/2026-11-27-1648-cl-13-gathers-an-overload-set-at-its-first-declarations-vtable-slot-in-reverse-declaration-order-but-writes-the-copies-in-declaration-order.md)
  (sml, aud111's ov1-ov3): in reverse declaration order, copies in declaration order; CVehicle's door slots 29-38;
  vtables byte-identical after #4267.
- [*Upward room and the payment menu*](../symptoms/2026-11-27-1648-upward-count-room-is-the-scarce-direction-so-price-a-precompiled-header-change-against-the-0-1-3-shifts-and-the-payment-menu.md)
  (aud107, bank): `/Yu` shifts of 0, -1, -3 only; class A empty; Bike.h's -2 and cheat.h's -3 tried; CPool's 15 per
  instantiation.
- [*EventHandler's 4b8760 is GetMaxBloodPoolRadius*](../symptoms/2026-11-27-1648-a-stubs-identity-and-use-can-come-from-both-binaries-literals-and-eventhandlers-4b8760-is-getmaxbloodpoolradius-held-by-a-three-part-rdata-knot.md)
  (ehs): the use from both binaries' literals (0x3f100002 = 0x3f400001²), and the three parts that land only together.
- [*Count the copies by cause and owner*](../symptoms/2026-11-27-1648-count-the-copies-left-by-cause-and-by-owner-so-the-unclaimed-causes-and-the-next-leads-show.md)
  (cen5): the method, and cpo's `cen.py` bug.
- [*Claims name kinds of lines*](../symptoms/2026-11-27-1648-a-claim-on-a-file-names-which-kinds-of-lines-it-covers-or-two-claims-overlap-by-silence.md)
  (aud109): vt1's and inc's overlap by silence.
- [*A wait loop on a line a job never prints*](../symptoms/2026-11-27-1648-a-wait-loop-on-a-line-a-job-never-prints-polls-on-after-the-job-ends-so-wait-on-the-job-and-check-the-pattern-against-its-output-first.md)
  (bank's 24 minutes): not doc64's `pgrep -f` trap, the same cure.

lp2's class-order result (#4260) needs no file of its own: it's doc64's later-pass file
([11-27-1301](../symptoms/2026-11-27-1301-cl-13s-later-passes-walk-held-items-in-definition-order-so-a-later-passs-clone-run-gives-the-headers-class-order-and-a-held-g-gives-its-constructors-place.md),
"a later pass's Clone run is the header's class order") applied to three more headers. aud111's tool race
(`--nonmatching` died once in compile_source on `os.remove` of AESoundManager.obj, and the rerun built) is one sighting
and isn't filed.

**The maintainer's fleet** (13:00Z on; #3750 and #3751). Ours kept off their files, and each claim named the other
fleet's files it wouldn't touch.

- **inc**: [#4256's entry](2026-11-27-1430-inc-units-include-orders-from-the-originals-copy-order.md) (the
  no-compile copy-order model, 43 units) and [#4265's](2026-11-27-1530-inc-events-h-includes-pedintelligence-and-taskattack-after-its-classes.md)
  (Events.h's two includes to its tail; VehicleModelInfo.h can't leave Vehicle.h, as VehicleType lives there).
- **stb** and **stb2**: [PedIntelligence's stubs](2026-11-27-1600-stb-pedintelligences-two-stubs-are-isthreat-and-cleardecisions-so-its-102-copies-come-out-in-order.md)
  (the ruling that a DWARF local with no location backs a use) and [the stubs left](2026-11-27-1540-stb2-frontends-init-stub-copped-in-dwarf-order-and-the-stubs-left.md),
  with why each one isn't named.
- **std**: [its entry](2026-11-27-1700-std-the-std-copies-are-misnamed-identical-copies-and-six-held-functions-at-androids-places.md)
  and [the misnamed-copies file](../symptoms/2026-11-27-1700-a-byte-identical-copy-nothing-calls-by-name-is-misnamed-not-misplaced-so-name-it-by-cls-emission-order.md).
- **hld** (the maintainer's): [its entry](2026-11-27-1525-hld-the-copies-that-cross-own-functions-are-functions-the-original-held-at-libgtasas-places.md),
  the same cause as zsrv's hld in six other units.
- **cpo2**: [its census](2026-11-27-1630-cpo2-census-of-the-694-copies-by-todays-rules-and-three-backed-moves.md)
  (#3751 7222686633), with a holder per cause and four items for the maintainer (below).
- **rst** (16:17Z on, no PR yet): TaskPartner's four GetTaskType copies as a FAKEMATCH direct use (#4269) and other
  small causes; it keeps off Pad.h (zsrv's `pad`) and EventHandler.cpp.

**Decided.** Definition order in a `.cpp` now follows libGTASA's DWARF, not the exe's emission order, wherever the
two differ (#4266, and the maintainer's #4263): the exe's order was right for own functions but undid the original's
holds. EventHandler's stub stays `EventHandlerReturnFloat` until its knot can land in one change. No FAKEMATCH tag was
added or removed by our PRs this round; #4262 and #4269 are the maintainer's.

**Open maintainer questions.** #3296 has no comment since sum8's addendum
([7219359007](https://github.com/Almamu/gtasa-pc-matching/issues/3296#issuecomment-7219359007), 13:20Z; checked
16:56Z), so all of it is open: its A items (the LINK 7 default flip, #4232's PostEffects rooms, foldsymptoms'
flattening, aud100's `? true : false`, GUID_NULL, q1(b) class K, q2 #4199, q3 script9's PCH, q5 486840's name, q6,
q7 Wanted; q4 is done) and its B1-B4:

| from | question | round 12 adds |
|-|-|-|
| sum8 B1 (aud107) | may DWARF-proven declarations PC lacks be removed as payments? | bank: every payment left is such a declaration (class A is empty), so B1 decides whether any `/Yu` change of +1 or more can land |
| sum8 B2 (pcc) | AnimBlendNode.cpp and AEFireAudioEntity.cpp into NO_PCH_UNITS? | nothing |
| sum8 B3 (dl2) | the EAX GUIDs and GUID_NULL | nothing |
| sum8 B4 (aud103) | copy order inside a header's own includes | used again: #4265 moved Events.h's own includes on its copy run |
| cpo2 1-4 (the maintainer's fleet) | the precompiled header's order (141 copies); Pool.h's whole layout (+30, which bank says is per unit); `~CAEPedWeaponAudioEntity() {}` needs a payment in Camera, Stats and PedGroup; streaming.obj | asked on #3751, for the maintainer |

**Next.**

- aud112's audit of pco's #4271 (merged), and `pad`'s CPad member order (claim 7223435517; Pad.obj's 7, hld's lead).
- EventHandler's knot as one change: GetMaxBloodPoolRadius with its use, AEWeather's AddAudioEvent behind
  UpdateParameters (no readable lever yet) and Events.h's block ahead of the task headers in EventHandler.obj.
- Count room: the next `/Yu` change of +1 or +2 pays with Bike.h's RemoveOnBikeAnims (-2) or cheat.h's three (-3),
  both tried, if B1 allows; re-price Pool.h's layout per unit before pairing it.
- sml's leads: CVehicle::GetHeightAboveRoad last in its group, Bmx's FindWheelWidth and BlowUpCar, the implicit
  members' first-user maps (Collision's four constructors, Automobile's and Trailer's `??_G`).
- hld's leads: AESoundManager's 16 (the `.pch` offset; pco's area), AudioEngine's 5, watercannon's 4, MemoryMgr's 3.
- lp2's leads for include order: TaskCollisionResponse.h ahead of TaskAnims.h (Android's order), TaskCar's
  UsesTandemSeating, TaskGoTo's CPathNode::GetCoors; TaskAnims' `~CTaskComplexPlayHandSignalAnim` hold.
- aud110's lead: Ped.cpp's and Automobile.cpp's file-local constants at Android's places, now that both files are in
  libGTASA's order. Untested.
- The maintainer's answers to the questions above.
