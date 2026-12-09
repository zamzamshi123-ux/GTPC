# A unit's emission order is its IL records in order, held on a late .pch inline, a later or held own record, or an implicit member first used there, except in a call cycle

Family: tools

**Symptom:** reorder.py finds no better order for a unit whose functions are one or two out of place, while moving one
function, or writing a call the way Android does, puts the object in the original's order (ord10, #3750, on 87975575d:
Collision.cpp, QuadTree.cpp, VehicleModelInfo.cpp, CustomCarEnvMapPipeline.cpp, TaskGangs.cpp and TaskPolice.cpp to
0). Its model is fitted to the object and treats a precompiled-header wait as fixed, so it can't see a wait that a
move starts or ends.

**How it works:** cl 13's C2 takes the unit's `ex` records (its own functions and the header inlines the unit parses
itself) in order. A record is compiled where it is unless one of these holds it:
- *a precompiled inline past it* (pch5, docs/symptoms/2026-11-25-1428-*): an inline of the `.pch` it reaches, directly
  or through the `.pch`'s own references, starts past its own `ex` offset;
- *a late precompiled inline* (ord6's rule inside the `.pch`): an inline it reaches that itself reaches a `.pch` record
  past its own offset, such as CVector::Magnitude on MagnitudeSqr, waits to the end, and so does every caller;
- *a unit record not compiled yet*: one defined further down, or one held itself. That includes the compiler's own
  members (a `??4` copy assignment, a `??_G` deleting destructor), whose record comes right after the function that
  first uses them, and a class template's members, whose records come at the end of the unit. So the first user of an
  implicit `operator=` waits for it when that `operator=` itself waits (replay.cpp's RestorePlayerInfoVariables on
  CPlayerInfo's, which calls CPlayerPedData's, generated after it).
- Not a call cycle: a reference to a record whose own references lead back to the caller doesn't hold it (Stats.cpp's
  DecrementStat and ProcessReactionStatsOnDecrement, streaming.cpp's RetryLoadFile and ProcessLoadingChannel).

The held records come out at the end of the unit in passes, in definition order, each once what it refers to is out.
Over the 347 game units cl 13 builds, that predicts 316 objects' own functions exactly: 255 of the 275 units already in
the original's order and 61 of the 72 that aren't, 9,168 of 10,114 functions (ord10's scratch `model10.py`, with
`gather10.py`'s records, backed up to ~/.cache/gtasa-maintainer/ord10/). The precompiled-header rule and the
own-record rule alone give 283 units; the late inline adds 30, the cycle exception 3. The misses are units whose
references include an address taken rather than a call (cheat.cpp's table of cheat functions), a template member
called but not waited for (OctTree.cpp's CPool<COctTree>::Flush), and streaming.cpp's RequestModel.

**Try:** search the definition order under that model, with each record's `ex` size moving its successors' offsets
and each implicit member moving with its first user (ord10's `search10.py`, one move, or two with `--pairs`), and
compile what it finds with `reorder.py SOURCE --order FILE` (try-func and the guard renames as for its own
candidates). A function held in the original whose body only differs from Android's by a call written out (Object.cpp's
IsObjectPointerValid, which Android has calling the IsObjectPointerValid_NotInWorld defined after it) or by a loop
that folds away (Pools.cpp's CheckBuildingAtomics, whose CPool<CBuilding>::GetSlot comes at the unit's end) is held
again by Android's text, with the same bytes.
