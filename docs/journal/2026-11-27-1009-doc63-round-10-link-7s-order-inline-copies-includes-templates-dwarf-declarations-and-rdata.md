# 2026-11-27: doc63, round 10: LINK 7's order, inline copies, includes, templates, DWARF declarations and .rdata

**Done.** Docs for round 10's LINK 7 order work after doc62
([its entry](2026-11-27-0619-doc62-round-9-landings-two-issues-closed-an-empty-inlines-copy-epilogue-returns-an-inlines-return-shape-and-the-data-moves.md))
and f21's census
([the maintainer's entry](2026-11-27-1000-f21-census-of-the-21-and-the-link-7-switch-checklist.md)), which this
doesn't repeat. Ten symptom files and this entry; two earlier files got update notes. Every PR below is merged but
#4244, all with the same bytes (build.py `matches`, 23343eaae1b8ec10).

| PR | pass | what | audit |
|-|-|-|-|
| #4229 | cm8 | DoControlsApply's and GUID_NULL's comments state the evidence; d3d9dxttex.c's header says VC6 copies the epilogue into each arm either way. Comment-only | (doc62's Next) |
| #4230 | doc62 | round 9 docs | docs |
| #4231 | fsf | the eight symptom files foldsymptoms refused now parse; `--dry-run`: 783 to fold, 649 already by hand | docs |
| #4232 | mvt | #2746: the movie tool's three tables from MovieTool.h's static table, paid by 11 declarations PC has nothing of; asm data 0x72a → 0x5e7 | aud101: **passes**; the count fixed in #4233; the rooms trade is the maintainer's |
| #4233 | aud101 | "11 declarations (22 symbols)", and PC keeps the seam remover's statics. Comment-only | (the audit's fix) |
| #4234 | cpo | #3750: 13 classes' member functions in libGTASA's DWARF order; seq3 1,097 → 1,050 | aud102: **passes with real problems**: 5 copy pairs reversed, IsDisabled's DWARF line missed, a split comment; fixed by #4240 |
| #4235 | dl2 | #2746: 8cd4d0's two bytes of 1 as Main.cpp's `MainUnusedData` (named, marked); a verdict on every asm data range left (0x5e3) | none yet |
| #4236 | f21 (the maintainer's) | the empty sub_452F90 as pedpath.cpp's first definition: own 21 → 20 | f21's gates |
| #4237 | f21 | text.cpp's four byte-identical twins named in cl's emission order: 20 → 18 | f21's gates |
| #4238 | f21 | the census of the 21 and the LINK 7 switch checklist | docs |
| #4239 | cp2 | four include moves backed by the original's copy order (Entity.h, Events.h, FileLoader_overlay.cpp, CarFXRenderer.cpp); seq3 1,045 → 1,002 | aud103: **sound**; TaskPolice's room -15..+32 → -6..+32 (cp2 hadn't measured a base); Entity.h's comments fixed in #4243; the Entity.h precedent is the maintainer's to confirm |
| #4240 | aud102 | the five pairs back, IsDisabled at libGTASA's Pad.h:805, the comment whole; seq3 1,045 → 1,044 on its base | (the audit's fix; pairreg 5 fixed, 0 regressed) |
| #4241 | cp3 | PedAttractor.cpp in libGTASA's definition order, ComputeEffect* after IsApproachable; seq3 1,001 → 986, `.text` 90.27% → 90.37% | aud104: running |
| #4242 | rdl | four units' data in the original's `.rdata` order (CustomBuildingDNPipeline, Init_overlay, CutsceneObject, PedIK); `.rdata` 89.58% → 89.97%; Init_overlay's room -0..+32 → -14..+32 | aud104: running |
| #4243 | aud103 | Entity.h's GetBoundRadius comments after #4239. Comment-only | (the audit's fix) |
| #4244 (open) | cp4 | Events.h's 64 GetEventPriority bodies after the classes in libGTASA's DWARF order, six kept in class for PedGroup's window (5f7800, room -3..+2); seq3 986 → 923, objects at the address 721 → 722, pairreg 54 fixed, 0 regressed | none yet |

No-PR passes this round: l7r (LINK 7 readiness, #3736 7211599194), uk3 (the three "unknown" own functions, #3750
7212303090), lrs (the per-commit LINK 7 series, #3736 7212999632), epm (VC6's epilogue copies on #2864, #2462,
#3024), irs (the return-shape lever on seven C2 numbering tags) and sum7 (#3296 7212796392).

**Counts** (doc63, fresh on main f273a7c9a = #4242, 09:50-09:52Z; #4243 since is comment-only): build.py `matches`
(23343eaae1b8ec10). `link7.py --compare`: **18** of 11736 own functions out of place, in 12 of 473 objects (21 in 14
at doc62's entry). seq3 over the real and `--emulate-order` maps
([11-27-0958](../symptoms/2026-11-27-0958-inline-copies-are-link-7s-hidden-order-21-own-functions-against-about-1076-copies-and-copy-order-changes-no-bytes-so-only-seq3-sees-it.md)):
**986** functions in 159 of cl's objects (1,097 in 164 on e7ada0d62), plus 28 in four rpworld library objects. Bytes in
place: `.text` **0x3c4413 of 0x42afd9 (90.37%)**, the first off at 403f20 (Building.obj); `.rdata` **0x40ba8 of
0x47f22 (89.97%)**, the first off at 858b10 (AEWeaponAudioEntity.obj); `.data` 100%. Objects: `.text` 721 of 883 at
the original's address (716 at doc62's entry), `.rdata` 322 of 342 laid out and 281 at the address, input groups `.rdata` 313 of 332,
`.data` 216 of 217, `.bss` 240 of 240. COMDATs from another object's run 0 of 16173. 65 of the SecuROM pass's 204
functions are off their address (74 at doc62's entry). `--emulate-order` is 100% in every section. data-coverage: asm/ holds 0x5e3 data
bytes, 0x0 of them defined by compiled sections. Issues: **25 open** (gh, 10:09Z): the 18 FAKEMATCH issues and #2746,
#3296, #3736, #3739, #3740, #3741, #3750. The maintainer closed #3403 at 07:59Z. `git grep 'FAKEMATCH (#' -- src`
gives 30 lines across the 18. Measurements: zsrv's scratch `fm/doc63/m/` (real.txt, emu.txt, both maps, seq3.txt,
seqobj.txt, datacov.txt).

**Learned.** One file per finding, all 2026-11-27-0958:

- [*Inline copies are LINK 7's hidden order*](../symptoms/2026-11-27-0958-inline-copies-are-link-7s-hidden-order-21-own-functions-against-about-1076-copies-and-copy-order-changes-no-bytes-so-only-seq3-sees-it.md)
  (l7r): 21 own against about 1,076 copies; no other gate sees copy order; gate copy work on seq3 and pairreg.
- [*cl 13 writes an inline's copy where its body is parsed*](../symptoms/2026-11-27-0958-cl-13-writes-an-inlines-copy-where-its-body-is-parsed-so-definition-order-decides-and-every-called-inline-gets-one.md)
  (cpo, aud102): definition order decides, every called inline gets a copy, `.pch` inlines in `.pch` order, the three
  use-order kinds, the census and #4234's batch.
- [*Implicit members and virtual inlines*](../symptoms/2026-11-27-0958-cl-13-writes-an-implicit-members-copy-at-its-first-users-slot-and-holds-the-user-and-a-classs-virtual-inlines-after-the-first-vtable-store-in-body-order.md)
  (cp4, #4244): corrects cpo's two use-order rules. An implicit member's copy is at its first user's slot, ahead of
  the user, which waits, and any compiled body is a user, nested; virtual inlines follow the vtable's first store in
  body definition order, not slot order, and one parsed after the anchor comes out at its own place.
- [*Class-template copies*](../symptoms/2026-11-27-0958-cl-13-writes-class-template-copies-at-the-units-end-classes-in-the-order-their-complete-type-is-first-needed-members-in-declaration-order.md)
  (cp3): T1-T5 (the unit's end, complete-type class order, declaration order, rounds, explicit instantiation) and
  PedAttractor.cpp. It refines decompiling.md's template-run row, whose classes come "in the order the file first
  uses" them.
- [*Every DWARF declaration of a class*](../symptoms/2026-11-27-0958-read-every-dwarf-declaration-of-a-class-not-just-its-entry-as-179-member-lines-sit-outside-it.md)
  (aud102): 179 lines outside the class entries, alldecl.py, the five reversed pairs and the pairreg gate.
- [*Include order from copy order*](../symptoms/2026-11-27-0958-libgtasa-records-no-include-order-so-the-originals-copy-order-is-the-evidence-a-header-pair-wrong-in-every-unit-is-an-include-inside-a-header-and-in-one-unit-a-cpp-include.md)
  (cp2, aud103): pairs.py's rule, libGTASA's zero `.debug_macinfo`, the Entity.h case and its caveat, IplStore's
  merge offset.
- [*`.rdata` order*](../symptoms/2026-11-27-0958-cl-13-writes-a-units-file-scope-data-in-reverse-definition-order-and-a-functions-literals-with-the-function-so-rdata-order-is-evidence-for-emission-order.md)
  (rdl, uk3): reverse definition order by section, literals with their function, `.pch` constants first, literal order
  as emission evidence (AECollision), EventHandler and AEWeather. 11-21-0118's file has an update note.
- [*Cancelling offsets*](../symptoms/2026-11-27-0958-two-wrong-offsets-that-cancel-pass-bytes-in-place-so-measure-link-7-per-commit-and-expect-a-right-fix-to-look-like-a-regression.md)
  (lrs, rdl): #4190 and #4194, the EventHandler warning, lrs's per-commit table.
- [*VC6's `je RET; jmp NEXT`*](../symptoms/2026-11-27-0958-vc6-lays-out-je-ret-jmp-next-as-jne-next-and-a-copy-of-the-return-block-so-an-early-return-flips-a-tests-polarity-but-cant-give-a-jump-to-another-label.md)
  (epm): `jne NEXT` plus a return-block copy; #2864's forms measured. irs's correction to the return-shape lever
  (the direction depends on what the inline returns, and none of the seven tags has the budget) is an update note on
  [doc62's return-shape file](../symptoms/2026-11-27-0612-cl-13-an-inlined-functions-return-shape-changes-its-callers-numbering-as-if-return-true-return-false-gives-each-copy-a-return-local-and-one-return-a-c2-temporary.md).
- [*The header's static table*](../symptoms/2026-11-27-0958-three-identical-unread-tables-in-three-units-data-are-a-headers-static-table-and-cl-13-writes-a-units-constants-in-first-declaration-order.md)
  (mvt, aud101): three copies, first-declaration order, and the seam remover's unread statics as evidence against
  removing PostEffects.h's declarations.

**Decided.**

- **The maintainer's ruling** ([#3296 7212981592](https://github.com/Almamu/gtasa-pc-matching/issues/3296#issuecomment-7212981592),
  07:57Z, round 4's question 6): the proved-blocked FAKEMATCH issues stay open, and the maintainer will look at them
  by hand. So no pass proposes closing one, or spends time proving one blocked again; one is reopened for work only
  with a new lever or new evidence (a new compiler model, a new DWARF or exe fact). It's the only answer on #3296 since
  2026-11-26 10:29Z (checked 10:09Z). Round 10's priority followed it: LINK 7's layout, data, audits.
- **f21's results** (the maintainer's agent, #4236-#4238, #3736 7214018459): own functions 21 → 18; none of the 18 has
  an allowed lever (6 precompiled-header gaps, 10 of the original's own holds, 2 the maintainer's calls: Wanted's fitted
  order and nullsub_409, which is #4216's K question); `build.py --link7` runs end to end and doesn't match (477,296
  bytes, the copies); with the order emulated both exes match. The switch checklist and its two routes (sources, or
  `emulate=True` in build.py's `link_with_link7`) are the maintainer's. Our agents keep off the 18 and the switch
  (the 08:06Z note on #3750); copies, `.rdata` and audits are ours.
- Copy order is evidence for include order where libGTASA has none (#4239, after #4190), with aud103's caveat open.
  No FAKEMATCH tag was added or removed this round.

**Open maintainer questions** (sum7's addendum, [#3296 7212796392](https://github.com/Almamu/gtasa-pc-matching/issues/3296#issuecomment-7212796392),
07:46Z, and since):

| from | question | status |
|-|-|-|
| sum6 1(b) | does class K cover dead blocks whose locals libGTASA's DWARF keeps (#4216's seven `if (0)` holds)? A no removes those holds (l7r: 21 → 28 at the time) | open |
| sum6 2 | #4199: accept RequestTxd's `.cpp` inline and close? | open |
| sum6 3 | #4010: a per-unit precompiled-header setting (script9)? rdl's Radar.cpp adds evidence (COLMISSIONMARKER wasn't precompiled) | open |
| sum6 4 | text.cpp's four twins renamed in config | done by the maintainer's #4237 |
| sum6 5 | 486840: DrawDebugCube or DrawDebugSquare? | open |
| sum6 6 | aud86's caveat: should removals skip members whose line spacing shows a body? #4232's payment rests on it | open |
| sum6 7 | Wanted: wnt's fitted order (1 → 0)? | open (f21: one of the 18) |
| sum7 B1 | LINK 7 by default: emulate the order now, or wait for the sources? | open; f21's checklist on #3736 |
| sum7 B2 | #4232's rooms: keep the merge, or put PostEffects.h's four back (aud101, before #4242: Camera -7..+5 → -11..+1, Init_overlay -0..+32 → -4..+32)? | open |
| sum7 B3 | tools: foldsymptoms flattens Try:..EOF into one cell (67 staged files with tables, 158 with code); data-rows.py `--grow` on an empty asm/bss | open |
| sum7 B4 | #2739's redundant `? true : false`; GUID_NULL's hand-written definition (and dl2's 22 EAX GUIDs, the same question) | open |
| aud103 | copy order overriding an include inside a header (Entity.h), against Android's text | new |

**Next.**

- aud104's audit of #4241 and #4242 (running), and an audit of #4235, which has none.
- #4244 (cp4) needs an audit and the merge. cp4's lead: a model of the pass-2 queue order for held Clone and `??_G`
  copies among held own functions (TaskFlee, TaskAttack); the six GetEventPriority bodies left in class if a backed
  change pays PedGroup.cpp's window.
- The copy classes in flight: cp5 (member order inside template classes, #3750 7214993935), and the maintainer's cpo on Pool.h (7215109523; cp3's lead: GetIsFree declared first,
  Flush from `~CPool`).
- Include leads: PedIntelligence.h and TaskAttack.h after Events.h's classes (7 of 9 units) once TaskPolice 68dc60's
  numbering is kept or paid (room -6..+32); PedGroup.obj's CPedTaskPair copy; what made the original's IplStore.cpp
  have less IL ahead of CEntity.
- `.rdata`: EventHandler's LeaderExitedCarAsDriver copy only together with AEWeather's literals (rlink.py first);
  UpdateParameters' city-noise-first order (Android's switch); Radar's 0x353 for #4010.
- uk3's nullsub_449 ahead of AreStencilShadowsEnabled (a .cpp definition order backed only by the copies; scratch
  `fm/uk3/t1-nullsub-first.diff`) and AECollision's GetIsPhysical copy, as copy work.
- PedAttractor's operator new/delete into the .cpp (libGTASA's :523/:530) with a backed payment for PedGroup's
  5f8180 (room -3..+2).
- The 179 out-of-entry declarations: copy-neutral, a cosmetic DWARF-order pass only.
- A comment touch-up: main's MovieTool.h:10-11 still says the two bytes after the third copy are in asm/; #4235 put
  them in Main.cpp.
- The maintainer's answers to the questions above.
