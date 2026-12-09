# 2026-11-25: symptoms from the header inline definition table, the emission-order statics and the COMDAT copy order (doc49)

**Done:** I wrote up our three #3750 and cleanup passes merged since doc48's #4109, and the rule from aud55's audit:

- ordf #4108: include order in carctrl.cpp and AEPedSpeechAudioEntity.cpp (281 to 278 out of place);
- ordw #4110: five header inlines put where libGTASA's DWARF defines them, then reorder.py on the units they change
  (278 to 215 of 11810, 93 to 83 objects);
- nit1 #4111: four same-bytes nits, one of which (Pad.h's wheel getters) put two COMDAT copies in the original's order;
- aud55 (no PR): how it checked Placeable.h's "the other callers inline it" note;
- ordc #4112, which merged while I worked: Camera.cpp's order (29 to 20, 215 to 206), scored on the statics'
  original addresses. It corrects ordf's "keep main's data order" constraint, which my first drafts had as a rule.

The branch started on main 63e59f452 (#4111 in) and took dd502c04c (#4112) before the checks. Every line of ours I cite
was read on it, and libGTASA's and Android's lines are marked as theirs. I re-read the DWARF lines from ordw's table
(`dwdefs.json`: matrix.h 122/123/242, ModelInfo.h 52/82/83/110, PtrList.h 134/183/218-279, Pool.h 80/81/93/97,
AnimManager.h 150, Timer.h 83/90), Android's Pad.h:362-363 and its history, the two wheel copies' bytes at
572e50/572e60, and the 24 direct calls to 439a80 in the compact exe.

New files (`2026-11-24-2353-`):

- **the DWARF table (order):** ordw's kit, the five headers with what waits and what each costs, each move's effect
  alone, the 215 total, the re-search carctrl needed (10 to 21 to 3), and the judgment calls: Pool.h accessors first
  instead of the DWARF's layout, BaseModelInfo.h at the top of ModelInfo.h, TaskPolice's 2 to 3, Timer.h left.
- **class templates (order):** Pool.h's accessors below New and Delete held every pooled operator new and delete.
  This corrects the census's "a template, compiled at the end anyway". Events.cpp's CEvent new/delete stay unexplained.
- **statics in emission order (data):** a static-free callee moved down holds its caller and moves the caller's
  statics (Camera's PlaneSpotterCam, 13). Holding them at main's order found nothing better than 29, but ordc's
  20 shows that was the wrong constraint. Moving a held function's own definition doesn't move it.
- **order-fragile key (tools):** player.h ahead of TaskGoTo.h keeps 42f3c0. The pad-at-the-ends test, the finding
  that the count windows weren't what held the fragile units, and evalc.py's trap.
- **COMDAT copy order (calls):** the copies follow the header's definition order, not first use (Frontend.cpp's wheel
  getters).
- **direct-call scan (tools):** aud55's way to check a "callers inline it" comment, with its limits.

New file (`2026-11-25-0016-`): **scoring statics (tools):** ordc's two measures against config/data's addresses, why
neither main's order nor link7's groups will do, and the FollowPed_SA/FollowCar_SA swap that lowers the exact count and
link7's `.data` bytes in place while the order improves.

Extended:

- 11-24-2250 (DWARF lines): the Translate lead taken by #4110, aud55's comment fix landed there, and the
  GetReverseHeading line now 27 (the declarations stay body-less).
- 11-24-2250 (cost): moving a body in saves what moving it out costs, reordering costs 0, and #4110's five net to 0.
- 11-24-1400 (#3750 count): 215 in 83 after #4110. Events.cpp's held GetColModel(int) pair was ModelInfo.h's.
- 11-24-1058 (ord6's rule): templates aren't an exception, and Timer.h is a place where PC's header differs from the
  DWARF's.
- 11-24-1059 (include moves): compare statics with config/data's addresses, not main's order.
- 11-24-1647 (rooms): a column for after #4110 (carctrl -16..+25, AEPoliceScanner -3..+3, StencilShadows -31..+1,
  SurfaceTable -31..+8, the rest unchanged).

**Cites:** #4110 reordered carctrl.cpp, Population.cpp, TaskSecondary.cpp and others, so I re-pointed the cites into
them from 27d2206eb to 63e59f452. `repoint3.py` moved 13 cites (11 in carctrl.cpp, one each in TaskGoTo.cpp and
TaskSecondary.cpp). By hand: carctrl.cpp:9069/9080 (two equal lines) to 2125/2136, and two Population.cpp cites that
were already off before 27d2206eb, ManageDummy's wrapped `if` (323-324, where repoint3's guess was wrong) and
AddPedAtAttractor's two `pPed`s (2175, 2195-2196). 35 more cites into these files didn't match our text at 27d2206eb
either. Some are libGTASA's lines and the rest were stale before this pass. I've listed them for a cite pass rather
than guess.

Camera.cpp's cites were re-pointed for #4112 too: `repoint3.py` moved 16, and I moved four more by hand (2136,
11741/12093, 2007/2015 and 5234/5391).

**Learned:**

- Comparing the whole DWARF table with our headers at once finds the waits one header at a time misses, and a set
  of moves toward it can pay for itself.
- The DWARF's layout is a strong lead, not proof: PC's Timer.h differs from it.
- Holding a function moves its statics, so a reorder's statics check covers functions that have no statics too, and
  the check is against the original's addresses: main's order isn't a reference.

**Next:** what holds Process_FollowPed_SA a pass longer than the original. CEvent's operator new/delete in the
original's second held pass (not the template rule). TaskPolice.cpp's three. A cite pass over the 35 cites into
carctrl.cpp, Population.cpp, Automobile.cpp, TaskSecondary.cpp and TaskGoTo.cpp that don't match our text.
