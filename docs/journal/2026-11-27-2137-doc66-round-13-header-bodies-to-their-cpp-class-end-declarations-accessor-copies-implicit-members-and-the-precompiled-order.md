# 2026-11-27: doc66, round 13: header bodies to their .cpp, class-end declarations, accessor copies, implicit members and the precompiled order

**Done.** Docs for round 13 after doc65
([its entry](2026-11-27-1656-doc65-round-12-dwarf-definition-order-vtable-anchors-overload-slots-the-payment-menu-and-the-ehs-knot.md)),
alongside the maintainer's fleet's own entries, which this doesn't repeat (below). Six symptom files and two
additions to earlier ones, and this entry. Every PR below is merged with the same bytes (build.py `matches`,
23343eaae1b8ec10); #4278 is an issue. Copy counts are seq3 for zsrv's PRs and the maintainer's own figure for theirs.

| PR | fleet | pass | what | audit |
|-|-|-|-|-|
| #4271 | zsrv | pco | precompiled.h names Quaternion.h after color.h: seq3 534 → 527 | aud112: **sound** (#3750 7224353397): same 57 files and macros, a 147-line block moves; a reconstruction of the order with no direct evidence possible, like #4017 and #4193 |
| #4272 | zsrv | doc65 | docs, round 12 | docs |
| #4273 | maintainer | rst | small causes at libGTASA's DWARF places, AEDataStream's and CGamma's constructors, TaskPartner's direct GetTaskType uses (FAKEMATCH #4269): 624 → 609 | the maintainer's gates; #4275 later turned its tags into notes |
| #4274 | zsrv | pad | Pad.cpp's nine CPad accessors as Pad.h in-class inlines that Pad.cpp calls, paid by 19 Pad.h declarations: seq3 510 → 502 | aud113: **sound** (7225061283), with the caveat that the payment moves Pad.h away from the DWARF and rests on q6 |
| #4275 | zsrv | evi | TaskPartner's four GetTaskType uses as U notes, closes #4269 (Android-side gtasa-android-matching#2752) | aud114: **holds** (7225423274), reproduced on both arches |
| #4276 | maintainer | pch7 | CTimer::GetDebugTimer is script's 4633d0, with ~CAEPedWeaponAudioEntity's body and Streaming.h's SetNext/SetPrev as payment: 596 → 587 | the maintainer's gates; landed with a LINK 7 image cost of about 360 bytes, accepted as temporary |
| #4277 | zsrv | imp | gMatrixList and CEventKnockOffBike's copy constructor at libGTASA's DWARF places: seq3 502 → 500 | aud115: **sound** (7226070753), cl 13's implicit-member rules refined |
| #4279 | maintainer | pch7 | Main's 53d480 stub as CDraw::InitialiseFog (FAKEMATCH #4278), GenericGameStorage.h's storage-failed bodies for its room: 585 → 568 | the maintainer's gates |
| #4280 | maintainer | uil | docs: the whole-unit IL shifts are intervals | docs |
| #4281 | zsrv | hdr2 | in-class members at libGTASA's body places in CPedIntelligence, CBaseModelInfo, CSetPiece and CPad: seq3 500 → 493 | aud116: **sound** (7227840307); the class-end form is a faithful stand-in for copy order, and the honest form breaks Camera, Stats and PedGroup |
| #4282 | zsrv | hld2 | CPlayerPedDataSaveStructure's Construct/Extract and CPPTriPlantBuffer's constructor and destructor in their `.cpp` at libGTASA's places: seq3 493 → 488, Init_overlay's room -15..+32 → -4..+32 | aud117: **sound** in what and where (7228300570); the four shouldn't be `inline` (libGTASA's are strong symbols): fix #4285, merged at 21:25Z as f175f49ee, same LINK 7 layout |
| #4283 | zsrv | inc2 | include lines in AnimBlendAssociation.cpp, Init_overlay.cpp, World.cpp and AudioEngine.h: seq3 488 → 477 | aud118: **clean** (7228183749); Explosion's vftable lost 862e60 as Collision's gained 862e64 |

After the table, the maintainer's dat merged #4284 (link7.py `--compare` leaves out names the reference has only as
another's, which changes the measure of objects laid out). No-PR passes this round: cen6 (the census by cause and
owner, #3750 7225423538: 596 copies, 231 of them unclaimed with no symbol cost), hld2's first half (`.cpp` definition
order has nothing left, 7226840125) and hdm (#4282's line kind for five more headers, claim 7227602272, still running
at 21:37Z with no table posted). aud117's #4285 merged at 21:25Z, changing only the four `inline`s and two header comments
(its gates: the LINK 7 map identical but for four `i` flags); the counts below are on its parent. The maintainer's
aeh docs (#4286) merged after them.

**Counts** (doc66, fresh on main 9f638205e = #4284, 21:26-21:30Z): build.py `matches` (23343eaae1b8ec10), before and
after the LINK 7 image check. `link7.py --compare`: **18** of 11724 own functions out of place, in 12 of 473 objects
(18 of 11733 at doc65's entry: the nine Pad.cpp accessors are copies now). seq3 over the real and `--emulate-order`
maps: **477** in 121 of cl's objects (534 in 129 at doc65's), plus 28 in four rpworld library objects. Bytes in place:
`.text` **0x3f2bcb of 0x42afd9 (94.73%)** (94.13%), the first off still at 404190 (IplStore.obj); `.rdata` **0x40ee4
of 0x47f22 (90.25%)** (the same), the first off still at 858b10 (AEWeaponAudioEntity.obj); `.data` 100%. Objects:
`.text` **762** of 883 at the original's address (751; aud118 had 759 on b24e271ba, before #4284's measure change),
`.rdata` 332 of 342 laid out and 290 at the address (328 and 286), input groups `.rdata` 323 of 332 (319), `.data` 217
of 217 (216), `.bss` 240 of 240. COMDATs from another object's run 0 of 16173. 43 of the SecuROM pass's 204 functions
are off their address. `--emulate-order` is 100% in every section. data-coverage: 0x0 of asm/'s 0x5e3 data bytes.
`build.py --link-only --link7`: **281,117** bytes of the image differ (compact), 277,426 (patched) (cen6's 287,855 and
284,165 on c61b535f4). Issues: **28 open** (gh, 21:22Z): 21 FAKEMATCH issues (doc65's 21 with #4269 closed and the
maintainer's #4278 opened) and #2746, #3296, #3736, #3739, #3740, #3741, #3750. `git grep 'FAKEMATCH (#' -- src` gives
33 lines across 21 issues. Rooms (aud118's on b24e271ba; #4284 changed only tools/link7.py and docs): Camera -12..+0,
Stats -8..+0, PedGroup -4..+1, ControllerConfig -6..+6, Init_overlay -4..+32, carctrl -20..+6, AEPoliceScanner
-4..+8, TaskAttack -13..+32, TaskPolice -31..+19, train -2..+32, AEPedSpeech -8..+32, EventHandler -8..+32, shopping
-14..+32. Measurements: zsrv's scratch `fm/doc66/m/` (real.txt, emu.txt, both maps, seq3.txt, datacov.txt,
link7build.log, times).

**Learned.** One file per finding, all 2026-11-27-2129, and two additions:

- [*A header body that libGTASA's DWARF and Android define in the .cpp goes there*](../symptoms/2026-11-27-2129-a-header-body-that-libgtasas-dwarf-and-android-define-in-the-cpp-goes-there-and-takes-its-symbols-out-of-every-other-reader.md)
  (hld2, aud117): `.cpp` definition order is exhausted for holds; the body move takes its symbols out of every other
  reader (Init_overlay -11), so it can pay; spell it without `inline`; PedAttractor, TaskCar and PedIntelligence
  blocked.
- [*A declaration at the class end gives a body after the class its copy order*](../symptoms/2026-11-27-2129-a-declaration-at-the-class-end-gives-a-body-after-the-class-its-copy-order-in-a-plain-class-but-not-in-a-class-template.md)
  (hdr2, aud116's t1-t9): the same point in a plain class, not in a template; the honest form costs about +5 and
  breaks three fragile functions; declaration DIEs with no linkage name.
- [*Accessors nothing calls are header inline copies*](../symptoms/2026-11-27-2129-accessors-nothing-calls-whose-copies-sit-in-their-classs-run-are-header-inline-copies-so-write-them-in-class-and-call-them.md)
  (pad, aud113): the exe calls one of nine, by a tail jump that's no evidence; +19 paid in Pad.h's own span, net 0.
- [*cl 13's implicit destructor at the first global of its type*](../symptoms/2026-11-27-2129-cl-13-writes-an-implicit-destructors-copy-at-the-first-global-of-its-type-and-a-constructor-needing-a-generated-helper-waits-to-the-end-of-pass-1.md)
  (imp, aud115): R9 and R10 after round 5's R1-R8; Collision's four constructors are misnamed identical copies.
- [*The original's precompiled order*](../symptoms/2026-11-27-2129-the-originals-precompiled-header-had-the-maths-and-animation-headers-early-and-timer-streaming-and-cutscenemgr-late-and-an-added-include-line-can-rebuild-that-order.md)
  (pco, aud112): the direction counts against own functions, the added Quaternion.h line and its preprocessed check,
  the measured blockers.
- [*Most include-order copies left can't move by include lines alone*](../symptoms/2026-11-27-2129-most-include-order-copies-left-cant-move-by-include-lines-alone-so-predict-each-move-with-the-include-model-and-compile-only-its-best.md)
  (inc2, aud118): 11 of 111, why the rest failed, inc2's model, and one-slot vftables that an include move reorders.
- evi's [*libGTASA can't see a call to an empty inline*](../symptoms/2026-11-27-1738-libgtasa-cannot-see-a-call-to-an-empty-inline-or-a-virtual-call-on-this-in-a-constructor.md)
  gains aud114's reproduction: whole `.o` files identical, and cl 13's side measured (the constant takes TaskPartner.obj
  off its address).
- doc65's [*wait loop on a line a job never prints*](../symptoms/2026-11-27-1648-a-wait-loop-on-a-line-a-job-never-prints-polls-on-after-the-job-ends-so-wait-on-the-job-and-check-the-pattern-against-its-output-first.md)
  gains inc2's sighting: `fixed` against pairreg's `FIXED`, 50 minutes, and re-armed waits piling up (21 background
  tasks at the end).

**The maintainer's fleet** (16:30Z on; #3751 and #3736). Ours kept off their files, and each claim named the other
fleet's.

- **rst**: [its entry](2026-11-27-1745-rst-small-causes-dwarf-member-places-held-constructors-and-taskpartners-direct-gettasktype.md)
  (#4273). It also showed cpo2's "EventHandler 66 → 90" was a measurement artifact.
- **pch7**: [GetDebugTimer](2026-11-27-1737-pch7-the-precompiled-headers-missing-bodies-cant-meet-the-copies-bounds-and-getdebugtimer-lands-with-caepedweaponaudioentitys-destructor.md)
  with [the precompiled bounds file](../symptoms/2026-11-27-1736-the-precompiled-copies-bounds-are-the-units-il-not-the-pchs-so-no-pch-content-change-meets-more-than-half-of-them.md)
  (#4276), and [InitialiseFog](2026-11-27-1858-pch7-mains-53d480-stub-as-cdraw-initialisefog-with-genericgamestorage-hs-storage-failed-bodies-for-its-room.md)
  (#4279).
- **uil**: [its entry](2026-11-27-1923-uil-the-whole-unit-shifts-are-intervals-and-the-audio-ones-are-aesoundmanager-hs-place-not-the-units-il.md)
  and [the lower-bounds file](../symptoms/2026-11-27-1923-a-header-whose-precompiled-copies-lead-every-object-gives-only-lower-bounds-so-a-units-fitted-shift-is-a-minimum-not-its-il-difference.md)
  (#4280): AESoundManager.h's copies lead every object, and carai says its Vehicle.h included AEVehicleAudioEntity.h
  after Physical.h.
- **aeh**: [its entry](2026-11-27-2330-aeh-the-audio-headers-out-of-the-precompiled-header-paid-by-pool-hs-dwarf-layout.md)
  (#4286, docs): the audio headers out of the `.pch` match when paid by Pool.h's DWARF layout, but the LINK 7 image
  gets worse through EventHandler's `.rdata`.
- **dat**: [its entry](2026-11-27-2043-dat-link-7s-data-side-every-object-left-follows-code-order-but-radars-pch-knot.md)
  (#4284), LINK 7's data side. aud118 handed it AEWeather's `.rdata` offset (#3736 7228184088).

**Decided.** zsrv approved #4282's line kind (a header body libGTASA and Android define in the `.cpp` moves there) for
its four files, with #4273's user-accepted CGamma move as the precedent (#3750 7226865811); hdm is pricing it for five
more headers. No FAKEMATCH tag was added by our PRs this round; #4275 removed #4269's four, and #4278 is the
maintainer's.

**Open maintainer questions.** #3296 has no comment since sum8's addendum
([7219359007](https://github.com/Almamu/gtasa-pc-matching/issues/3296#issuecomment-7219359007), 13:20Z; checked
21:23Z), so all of doc65's list is open: its A items (the LINK 7 default flip, #4232's PostEffects rooms, foldsymptoms'
flattening, aud100's `? true : false`, GUID_NULL, q1(b) class K, q2 #4199, q3 script9's PCH, q5 486840's name, q6, q7
Wanted) and B1-B4. **q6 is now load-bearing**: sum6's q6 (should removals skip members whose line spacing shows a
body?) and sum8's B1 (may DWARF-proven declarations PC lacks be removed as payments?) decide three merged payments.

| payment | what it removed | if the members must stay |
|-|-|-|
| #4232 (mvt, #2746) | 22 declarations PC has nothing of, most of them libGTASA's (mblur.h, PostEffects.h, TaskPlayer.h, Boat.h, train.h), for Camera.cpp's movie-tool table | Camera (-12..+0) needs the room again, and PostEffects.h's four are Init_overlay's too |
| #4251 (pgp) | #3528's six queue declarations in Events.h (libGTASA's and Android's) | they return at -10 in PedGroup.cpp (sum8 B1) |
| #4274 (pad) | 19 CPad declarations at libGTASA's Pad.h:451-547, probably unused one-line inlines | about +19 in Camera, Stats, ControllerConfig and train, with no upward room in Camera or Stats |

New for the maintainer this round, posted on #3750: whether precompiled.h should name only `.bss`-proven headers
(aud112: then #4271's line, matrix.h's and color.h's need one decision); config/matched's Collision rename (imp,
aud115); functions.csv's 53ee00 label, which is LeftShoulder2JustUp (aud113); the class-end form, which aud116 would
accept untagged; and aud117's lead that other `inline` out-of-class definitions in `.cpp` files may be strong symbols
in libGTASA. cpo2's four items stay asked on #3751.

**Next.**

- hdm's priced table for StopBopping, CPedStuckChecker(),
  ClearJoyInfo, GetHeight and ReduceVehicleDamage; a sweep for other `inline` `.cpp` definitions libGTASA has as `T`.
- Count room: #4282's Init_overlay -11 is the first payment of its kind; look in hld2's `hdrdefs.txt` for header bodies
  whose readers include Camera, Stats or PedGroup, so a backed move can pay there.
- inc2's leads: PedIntelligence.h's own includes (TaskSecondary.h, TaskGoTo.h ahead of its bodies), measured for count
  first; Entity.h's ColModel.h (-2, if streaming's one reversed pair is accepted); more own IL ahead of
  AnimBlendAssociation.h in AnimBlendUpdate.
- pco's blocker: a backed include or definition in Gangs.cpp ahead of ChooseGangPedModel, which would let Streaming.h
  move later (16 rows).
- imp's lead: fluff.h's `~CEscalator() {}` as an implicit destructor; R10's late global constructors class by class.
- hdr2's leads: CPathNode's four accessors after CPathFind (+4), aud116's free CPad block reorder (Script, Phones,
  Cutscenes, ShortCut) and #4240's IsDisabled comment.
- The maintainer's answers above, q6 first.
