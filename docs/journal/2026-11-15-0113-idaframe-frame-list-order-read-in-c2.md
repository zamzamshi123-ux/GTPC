# 2026-11-15: idaframe, how cl 13 builds the frame list, read in C2.DLL

**Done**
- Read the frame pass's list building in a copy of cl 13's `C2.DLL` (names and notes in
  `/home/owner/.cache/gtasa-pc/ida/frame/NOTES.md`): `1075c033` resets (`1075c096`), walks (`1075bdb7`), numbers
  (`1075bc3f`), works out per-block use/def sets (`10776561`) and the live sets (`107778c7`), then packs (`10777084`).
  The walk goes over the block list (`[fn+8]`, linked by `+0`), from each block's first tuple to its end marker (kind 26,
  op 706, never real), and for each real tuple hands `1075cca1` every source operand and then every destination
  operand that names a variable of kind 3, 4 or 5 still in memory (operand kinds 2/3 direct, 5/6 through an address),
  and at a call (op 670) every variable of its alias operand (kind 0Ch). `1075cca1` adds a weight of 1 (ebx, constant),
  puts a new variable after all of its size or smaller, and moves a variable that gains a reference ahead of the
  same-size ones with strictly fewer. tools/frame-model.py's `relist` is this exactly.
- A hook (private kit, `hk.py`) marks each block the walk enters in the `frame refs` line: the block list is the
  `order regs` instruction order, label for label, in RenderBoatWakes and the small cases.
- Small cases (`volatile` ints; calls returning structs; `/GX` with and without a destructor object): ties go by the
  moment of reaching the count, if/else arms by IL order; a struct argument built by a constructor is a frame `$T`
  (each member store and copy load counts) and the outgoing argument area is `sub esp`/`push` at the call, never a
  frame slot; without exception handling an address-only local or `$T` is live with nothing and shares freely.
- Applied:
  - 6a8c00 `CAutomobile::ProcessBuoyancy` MATCHES: an extra block after GetSpeed with an inline-constructed `CVector`
    becomes the last EH alias group, so GetSpeed's `$T` leaves the alias and shares the damage calculators' slot
    (FAKEMATCH #2552: the local and its initialiser are guesses; Android's line table is empty there).
  - 6ed9a0 `RenderBoatWakes`: proof in its comment: the original needs fWaveZ to reach its third reference after
    LoopBoats (outer latch), i.e. its call walked after the latches or one reference fewer; 12 forms tried, none.
  - 51b850 `Process_DW_BirdyCam`: with the realigned diff all 199 stack operands line up; every 2-, 4-byte and named
    12-byte slot has the original's members but for targetUp, and the 12-byte temporaries pack differently; no change
    of one or two reference counts reproduces them, so their live ranges differ too (notes in its comment).
  - 604500 `ScanForCollisionEvents` isn't frame-only (184 masked instructions): its three 4-byte slots have the
    original's members and are rotated because the heading slot carries 31 references (key 7750) where the original's
    has at most 22, from the code that still differs.
  - 5d8590 was claimed by another agent within the last hours; the other frame-only drafts of `rank-drafts --stack`
    (5ea220, 747eb0, 41da30, 588050) too, so they were skipped.

**Next**
- Which block order the optimiser leaves at `order regs` (it isn't the source's: RenderBoatWakes' exit block sits third)
  is what decides most ties; that's in the layout before register allocation, not read here.
