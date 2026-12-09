# A constructor's mem-initializer stores keep the lines they're written on, so libGTASA's store lines give the list's order, and stores above the brace row are a list

Family: order

**Symptom:** a constructor's exact r15c splice is byte-identical to libGTASA, but the rows come in another line order
than ours. Either our mem-initializer list names the members in another order than libGTASA's store lines, or ours
sets the members in the body while libGTASA's stores sit on lines above the constructor's `{`.

**Try:** clang gives each mem-initializer's store the line its entry is written on. Both clang and cl 13 still
initialise in declaration order, so the list's text order never changes a byte. libGTASA's store lines therefore give
the original's text order of the list, and a store on a line above the `{` row (the prologue row, where the vtable store
also sits) can only be a list entry. ord2 (#4012) put 89 constructors in that order, all with the same bytes. Each row
below was re-read:

- **A list in another order.** `CTaskSimpleSitDown::CTaskSimpleSitDown` (631030) has the base constructor at 1307:3,
  then `m_bIsFinished` (`strb [r0, #9]`) at 1308:3, `m_pAnim` (`str [r0, #0xc]`) at 1309:3 and `m_sitOnStep` (`strb [r0,
  #8]`) at 1310:3, with the vtable store on the `{` row 1311:1. The members are declared `m_sitOnStep, m_bIsFinished,
  m_pAnim`, so the list's text order is the only thing the lines can show. It's now `m_bIsFinished(false),
  m_pAnim(NULL), m_sitOnStep(sitOnStep)` (TaskBasic.cpp:738-743, after bse put the base first). 47 lists were reordered
  like this, in 13 Task files and PedAttractor.cpp.
- **Body stores that were a list.** `CEventVehicleCollision::CEventVehicleCollision` has its eight member stores on
  1043:3 to 1050:3, all above the `{` row at 1051:1, and CEvent's inlined constructor's two stores on 48:3 and 49:3.
  So both are lists (Events.cpp:102-105, 697-708). 42 constructors' leading body stores moved into a list this way:
  CEvent and 34 more in Events.cpp, and seven Task constructors. Moving them changed no cl 13 byte in any of the 42,
  bit-fields included.
- **A body store at the list's end.** `CTaskComplexAvoidEntity::CTaskComplexAvoidEntity` has its stores on 4060 to 4065
  and `{` on 4066. The last line, 4065:3, is the store our body made, `m_bDoingIK = false;`, so it joined the list as
  the last entry (TaskGoTo.cpp:2525-2532).

Entries with no row of their own, because their stores merged or there are none, take the list's free lines in our
existing order. Their order isn't evidenced either way. A list whose rows fall outside the lines just above the `{`, or
that has a multi-line entry, needs placing by hand. Leads that stay: `CLoadMonitor::CLoadMonitor` (mobile's body is 23
lines longer), `CTaskComplexProstituteSolicit`'s 12 bit-field entries with no rows, `CTaskComplexWander` (libGTASA's
list has two more lines than our entries) and `CEventGroup::CEventGroup` (its loop rows are on the `{` line). The kit is
`~/.cache/gtasa-pc/fm/ord2/` (`ordx.py` finds the inversions, `prop.py` reorders a list, `conv.py` moves body stores
into one), and the table is `~/.cache/gtasa-pc/fm/ord2-result.txt`.

**The base class's call places an explicit base initializer (aud41, #4032).** With an implicit base initializer,
r15c puts the `bl` to the base constructor on the signature line. Where libGTASA has it at column 3 on the list's
first line, the list started with an explicit `CTaskSimple()` or `CTaskComplex()`. `CTaskSimpleSitIdle` (631160) has
it at -4:3 and `CTaskComplexWalkRoundCar` (6541b0) at -8:3, so both lists now start with the base, and a `CTaskTimer`
member's explicit default initializer gave up its line (the member gets the same constructor call either way). mil
(#4028) put 40 more constructors' stores where the rows put them, and aud41 left seven more base-call constructors as
leads (`~/.cache/gtasa-pc/fm/aud41-result.txt`).

This is the cheapest backed order fix there is: it costs no byte and no symbol. Most of the sweep's other "order" flags
weren't real, as
[the rsw12 caveats](2026-11-24-0257-rsw12s-sweep-classes-over-report-line-0-is-the-first-rows-line-order-flags-come-from-androids-inlined-callees-and-e-is-no-list-not-no-location.md)
say.

**mil's sweep of the other 553 constructors (#4028) added three readings.** It moved 40 constructors in 18 files, with
the same bytes. Each row below was re-read:

- **A row on the signature line, at the column after `) : `, is a list written on that line.** `CPedIK::CPedIK` (5fd8c0)
  stores `m_pPed` at 49:30, on its decl line, which is `CPedIK::CPedIK(CPed *pPed) : m_pPed(pPed)` (PedIK.cpp:35).
  `CMemoryHeap::CMemoryHeap` (72e860) has its only store at 128:30 and its `}` at 130:1 (MemoryHeap.cpp:87).
  `CAEWaveDecoder` (503250) calls its base at 3:57, the decl line, so `: CAEStreamingDecoder(stream),` ends that line
  and the two stores (4:3, 5:3) are list lines before the `{` at 6:1 (AEWaveDecoder.cpp:12). `CMatrix::CMatrix(const
  CMatrix &)` (59bcf0) stores `m_pRwMat` at 31:38, inlines `operator=` on 33 and has its `}` at 34:1, which leaves no
  body line for a second store, so the list holds both entries on the signature line (Matrix.cpp:6).
- **A leaf constructor has no prologue row, so find its `{` by the vtable rows.** `CEventGroup::CEventGroup`
  (4ab340) starts at the loop's 16:21, and its `{` row is the vtable load and store at 13:1, at the same code offsets
  as our splice's `{` rows. The stores at 11:3 and 12:3 sit above it, so they're a list (EventGroup.cpp:10-13). ord2
  had left it undetermined.
- **An entry with no row of its own stays after its neighbour first.** That often fills libGTASA's free lines
  exactly. `CTaskComplexReactToAttack` (620b00) calls its base at 4911:3, stores on 4912, 4913, 4914 (one `strd` for
  two members), 4916 and 4917, and has its `{` at 4919:1. Keeping `m_iPedHitDir` and `m_bHasAborted` after their
  neighbours puts them on the free lines 4915 and 4918 (TaskAttack.cpp:3879-3887). Where that would scatter them
  (`CPedIntelligence`) or libGTASA's list has more or fewer lines than ours, only the rowed entries' order changed.

Since then aud42 (#4047) gave twelve more constructors an explicit base initializer, ten of them read from an
inlined base's call line, and mil2 (#4042) found the `{ Init(); }` bodies. Both are in
[the inlined constructors file](2026-11-24-0551-an-inlined-constructors-call-line-shows-how-a-constructor-was-written-decl-plus-0-is-an-implicit-base-a-list-line-an-explicit-one-and-a-same-class-init-at-decl-plus-2-a-body-of-init.md).
mil2 also landed aud41's seven base-call leads and mil's three waiting on #4017 (ProstituteSolicit's 19 body stores
into the list, Facial's two list entries into the body, HoldEntity's list order). Use rsw12's whole-definition splice
for any list form: splx.py and splxf.py splice only the body, so the list stays Android's (aud41).

**Byte-different splices still give the lines: pair the stores by member offset (mil3, #4055).** Where the splice's
bytes differ from libGTASA's (a PC-only value, a mobile edit), the rows can't be paired by code offset. mil3 aligned
the two instruction streams on their equal runs and then paired each store by its `[reg, #imm]`, the member's offset.
An `stm` or `strd` that merges two members hides one of them, so read those from the listing by hand. mil3 landed four
constructors this way, all with the same cl 13 bytes:

- `CColModel::CColModel` (40fb60, decl 406) stores `m_pColData` (`str [r0, #0x2c]`) at 407:2, `m_level` (`strb [r0,
  #0x28]`) at 408:2 and reads the bit-field byte at 409:2, all above the `{` at 411. So those three are a list, and
  `m_useSingleAlloc` takes the free line 410. `m_deleteUncompressed` stays in the body, as libGTASA's row at 413:23
  is that line's `=`. PC sets it to `true` where mobile clears it, which is why the bytes differ (ColModel.cpp:474-482).
- `CAEDataStream`, `CTaskSimpleClimb` and `CTaskSimpleSwim` lists now follow libGTASA's store lines
  (AEDataStream.cpp:190-200). libGTASA's extra last line in CAEDataStream is mobile's `m_pHeader`.

The other 15 byte-different splices were already in libGTASA's order. `CTaskComplexWander` and `CPed`, left as leads
above, are settled by their inlined constructors' call lines, in
[the inlined constructors file](2026-11-24-0551-an-inlined-constructors-call-line-shows-how-a-constructor-was-written-decl-plus-0-is-an-implicit-base-a-list-line-an-explicit-one-and-a-same-class-init-at-decl-plus-2-a-body-of-init.md).
mil3's kit is `~/.cache/gtasa-pc/fm/mil3/kit/` (`alscan.py` does the alignment and pairing).
