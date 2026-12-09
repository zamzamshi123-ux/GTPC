# libGTASA's DWARF definition lines for every header inline find the headers where a caller waits in one build and not the other

Family: order

**Symptom:** after the definition-order passes, `link7.py --compare` still has a few hundred functions out of place,
spread over many units, and reorder.py finds nothing better in each. They are held to the end of their unit in ours
and not in the original, or the other way round, because of an inline in a shared header that one build has ahead of
its callee and the other behind it (ord6's rule,
[11-24-1058](2026-11-24-1058-an-inline-that-calls-an-inline-whose-body-comes-later-is-compiled-at-the-end-of-the-unit-and-no-il-releases-its-callers.md)).

**Try:** build the whole table at once and compare it with our headers, instead of one header at a time. ordw (#4110,
#3750) did this with ordy's reading of the specification DIEs
([11-24-2250 (DWARF lines)](2026-11-24-2250-libgtasas-specification-dies-give-each-header-inlines-definition-line-so-an-in-class-body-the-dwarf-has-after-the-class-shows-which-inlines-waited-in-the-original.md)).
Its kit is in `~/.cache/gtasa-pc/fm/ordw/kit/`:

- `dwdefs.py DUMP OUT.json` reads an `llvm-dwarfdump --debug-info` dump of libGTASA (11 s) and gives every member
  function's declaration (file and line) and its definition DIEs (a line, or none for a body in the class). Of these,
  4386 are header inlines, demangled and counted once across template instances.
- `dwhdr.py HEADER` prints one header's table: line, function, definition line, in-class or no definition.
- `ourpos.py WT hdr-inlines.json` finds where our headers define each one (a rough name and parameter-count match).
- `flips.py WT` lists caller/callee pairs in one header whose order differs between the two. It matches by name only,
  so most of what it flags are pairs across classes. Check each by hand.

Five headers differed in a way that changes waits. All the lines below are libGTASA's, from the DWARF:

| header | libGTASA | ours before #4110 | what waits | symbols per reader |
|---|---|---|---|---|
| matrix.h | `Translate(float, float, float)` after the class (242), `Translate(const CVector &)` in it (123) | both in the class, float overload first | `Translate(const CVector &)` and its callers: QuadBike's PreRender, Vehicle.cpp's and Automobile.cpp's | +4 |
| ModelInfo.h | `GetModelInfo(int)` after the class (110), `GetColModel(int)` and `GetBoundingBox(int)` in it (82, 83) | the other way round | every caller of `GetColModel(int)` and `GetBoundingBox(int)`: Entity, World, Object, Vehicle, TaskGoTo, Interior, Ropes, Physical, garages, Trailer, carctrl, Events | -2 |
| PtrList.h | the lists' `Remove(void *)` at 134 and 183, ahead of the nodes' Add and Remove (218-279) | after the nodes' | the lists' Remove and their callers (Entity.cpp, QuadTree.cpp) | 0 |
| Pool.h | `GetIsFree`, `GetReference`, `SetIsFree`, `SetReference` in the class (80, 81, 93, 97); `New`, `Delete`, `Init` and the rest after it (197-424) | accessors in the class, below `New` and `Delete` | nothing in libGTASA; in ours, every pooled class's `operator new` and `delete` ([2353 (templates)](2026-11-24-2353-class-template-members-wait-by-the-same-rule-so-a-pools-flag-accessors-below-new-and-delete-held-every-pooled-operator-new-and-delete.md)) | 0 |
| AnimManager.h | `GetAnimBlendAssoc` in the class (150) | after the class | nothing (the payment) | -2 |

#4110 put ours in libGTASA's order for the first four, as matrix.h:107-108 and 145-150, ModelInfo.h:6, 41, 79-80 and
85-88, PtrList.h:105-142 and Pool.h:19-37 now have them. matrix.h and AnimManager.h are in the precompiled header, so
their +4 and -2 reach every unit. ModelInfo.h's -2 reaches every unit that reads it, which is every count-fragile cl
13 unit but SurfaceTable.cpp. The net is 0 in all of those, and +2 in SurfaceTable, inside its room. What each kind of
move costs is in [11-24-2250
(cost)](2026-11-24-2250-moving-an-in-class-inline-body-after-its-class-costs-one-symbol-plus-one-per-parameter-in-every-reader-and-can-make-a-unit-that-relied-on-its-il-start-waiting.md).

**Measured** (ordw, each move alone on 2305afcfe, at 281 of 11810 out of place, before any reorder):

- matrix.h: 277, in 92 objects (QuadBike 1 to 0, Vehicle 6 to 4, Automobile 8 to 7).
- PtrList.h: 279 (Entity 3 to 2, QuadTree 2 to 1).
- Pool.h: 277 (Ped, Object, Vehicle and PedIntelligence one fewer each).
- ModelInfo.h: 266, in 87 objects, the largest effect. Some units got worse before reordering: carctrl 10 to 21,
  Population 7 to 10.

All five together, then `reorder.py --rounds 2` on the units they change, took the count from 278 to 215 of 11810 on
27d2206eb (#4108 in), and from 93 objects to 83. COMDATs from the wrong object stayed 0 of 16173, `.rdata` went from
296 to 298 of 331, and no object's `.data` or `.bss` layout changed. The bytes are the same. reorder.py gave carctrl
19 to 3, Population 10 to 2, PedGeometryAnalyser 4 to 0, TaskCarUtils 3 to 1, TaskSecondary 3 to 1, TaskCar 2 to 1,
TaskGoTo 4 to 3, Automobile 6 to 3 and TaskAttack 7 to 6. TaskPolice.cpp went from 2 to 3, the only unit that got
worse. Its three are ArrestPed's CreateFirstSubTask, PolicePursuit's CreateSubTask and KillCriminal's ControlSubTask,
and reorder.py finds no better order.

**A unit tuned around the old waits needs a fresh search.** carctrl.cpp's definitions had been ordered for the held
state of the old headers, so the ModelInfo.h move alone took it from 10 to 21. With all five moves, a new reorder.py
search brought it to 3.
Judge a header move only after reordering every unit it changes, as ord6 found for Timer.h.

**Judgment calls** (in #4110's body, for the maintainer):

- Pool.h isn't the DWARF's literal layout. Defining `New`, `Delete` and the rest after the class would cost a
  declaration and a definition per function in every Pool.h reader. Moving the four accessors to the top of the
  class gives the same waits, none, at no cost. Only the declaration order differs from libGTASA's.
- ModelInfo.h now includes BaseModelInfo.h at the top. The in-class bodies of `GetColModel(int)` and
  `GetBoundingBox(int)` need `CBaseModelInfo` complete, so the original must have had it ahead of the class. Android
  includes it after the class, as its own bodies are there.
- Timer.h was left as it is. By libGTASA's DWARF, the in-class `GetTimeElapsedInMilliseconds` (83) calls
  `GetTimeStep`, declared further down the class (90), so its callers would wait. But ord6 measured three of them in
  place in the original. So PC's Timer.h differs from libGTASA's there, and the table is a strong lead, not proof:
  test each move by its count after the reorder.

LinkList.h, Route.h, pathfind.h, PedIntelligence.h, Entity.h and Placeable.h's code had flagged pairs too, but they
were across classes or waited both ways, so nothing changed there.

**Audited (aud56, on 63e59f452, no PR).** `dwdefs.py` and `flips.py` match by name. aud56 re-derived every row
above by DIE offset instead (its `dwpos.py DUMP REGEX` follows each definition DIE's `DW_AT_specification` back to
its declaration DIE; `~/.cache/gtasa-pc/fm/aud56/kit/`), and all five moves match libGTASA's DWARF. The judgment
calls hold up:

- **AnimManager.h is a correction, not only a payment.** libGTASA's DWARF declares `GetAnimBlendAssoc` at 150, and its
  definition DIEs, in 15 compile units, have no line of their own: a body in the class. Ours had it after the class
  because the commit for #679 (4a66a4f6c) copied Android's text (Android's AnimManager.h declares it at its line 109 and
  defines it after the class at 136). That's Android's own layout, not one copied from ours. So the -2 that pays for the
  other moves comes from a header the DWARF backs, and it doesn't steer anything.
- **Pool.h's accessors-first is the cheapest layout with the DWARF's waits.** The DWARF's literal layout puts about
  15 bodies after the class (the constructors at 107 and 126 too, which the "197-424" of the table above and of
  Pool.h:20 leaves out), at 1 plus the parameters each: roughly 30 symbols in every Pool.h reader, for the same
  waits. Android's Pool.h doesn't help, as it has PC's old layout.
- **ModelInfo.h's BaseModelInfo.h at the top is a fair inference.** The DWARF's in-class GetColModel(int) and
  GetBoundingBox(int) need `CBaseModelInfo` complete before the class ends. Android includes it after the class
  (its own layout, which follows from its after-class bodies), so the original had it ahead of the class somehow, and
  the include at the top is the simplest readable way.
- **TaskPolice.cpp's 2 to 3 is the cost of a correct ModelInfo.h.** `CTaskComplexPolicePursuit::CreateSubTask` waits
  on the in-class `GetColModel(int)`, which the original's text calls there: libGTASA inlines it at its
  TaskPolice.cpp:1311. No definition order gets under 3. ordr's #4113 got it back to 2 by writing the inline's body
  out at the call
  ([11-25-0139 (written out)](2026-11-25-0139-a-caller-held-by-a-waiting-in-class-inline-comes-out-in-place-when-the-inlines-body-is-written-out-at-the-call.md)).

**Re-checked after #4110 (ordr, #4113).** ordr regenerated the comparison on main 63e59f452 and matched it against
the held functions of all 82 units with anything out of place. Every flip left is a name collision across classes,
so no header move pays: PedIntelligence.h's GetTaskSecondaryDuck, Say and Attack call CTaskManager's
GetTaskSecondary, not CPedIntelligence's; TaskBasic.h's `Contains` makes virtual GetTaskType calls; LinkList.h's
`CLink::Insert` against `CLinkList::Insert`; Route.h, PtrList.h, CustomBuildingRenderer.h and pathfind.h likewise; and
Placeable.h's GetRoll calls the matrix's GetRight and Magnitude2D, which the precompiled header has anyway.
