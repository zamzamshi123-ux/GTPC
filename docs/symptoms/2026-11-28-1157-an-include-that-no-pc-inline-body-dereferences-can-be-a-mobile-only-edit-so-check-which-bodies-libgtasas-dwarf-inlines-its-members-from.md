# An include that no PC inline body dereferences can be a mobile-only edit, so check which bodies libGTASA's DWARF inlines its members from

Family: calls

**Symptom:** Android's header includes a header that ours would rather not, because in ours it holds functions the
original doesn't hold, or puts copies out of the original's order. Dropping it reads as going against Android's
text. vtg2 met one in #4319 (29561fbe6). TaskCollisionResponse.cpp parses TaskCollisionResponse.h first, as Android's
:10-11 and the original's copies have it. Android's TaskCollisionResponse.h includes Entity.h, which brings Placeable.h's
GetPosition in ahead of the precompiled CMatrix::GetTranslate it calls (pcw's `waits.py`: GetPosition at IL 0x231c,
GetTranslate at `.pch` 0x4cf9, a gap of 10,717. vtg2 quoted 10,661, a gap read on the /Od `.pch`:
[the three `.pch` file](2026-11-28-1540-build-pch-keeps-three-pch-files-per-header-digest-and-the-od-one-is-written-last-so-name-the-o2-one-by-pch-path-and-read-waits-py-as-gaps.md)). With that, every
own function that reads a position waits
([11-25-1428](2026-11-25-1428-a-precompiled-inline-holds-its-caller-when-its-offset-in-the-creators-il-is-past-the-callers-offset-in-the-units.md)):
own functions out of place 16 → 27, 11 of them in TaskCollisionResponse. The original holds none of them
(HurtPedWithCar's ProcessPed at 653f90, WalkRoundCar's constructor at 6541b0 and on).

**Try:** check whether any inline body in PC's header dereferences the included classes, and if mobile's does, where.
aud127 (#3750 [7238612572](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7238612572)) did both
for #4319:

- **PC's header:** no inline body dereferences a CEntity or a CAnimBlendAssociation. Clone passes the pointers to
  constructors, GetObject and GetVehicle return them with const added, and the DiveFromAttachedEntity constructor
  passes NULL. Forward declarations are enough. Android's header doesn't include AnimBlendAssociation.h either: it
  forward-declares it, so that half follows Android's text outright.
- **libGTASA's DWARF** (TaskCollisionResponse.cpp's CU): the only CEntity members inlined from the header are
  CEntity::GetType and GetIsTypePed. All their call lines (libGTASA's TaskCollisionResponse.h:90, 133, 548, 708 and 803)
  are inside the mobile-only `Serialize()` methods of EvasiveStep, ComplexEvasiveStep, WalkRoundBuildingAttempt,
  WalkRoundObject and EvasiveCower. PC's CTask has no Serialize: Task.h's vtable ends at MakeAbortable, ProcessPed and
  ControlSubTask. So Android's `#include "Entity.h"` serves code PC doesn't have.
- **Android's place fails too.** Entity.h where Android has it, after TaskTypes.h (aud127's trial `and1`), gives own
  functions 27, seq3 320, 106 of TaskCollisionResponse.obj's rows off and `.rdata` in place 99.62% → 34.32%.
- **Other readers:** script9, Events, EventHandler, NetMessages, TaskGoTo, TaskJumpFall and TaskSeekEntity build with
  every section identical.

With the drop and the include swap, all 161 of TaskCollisionResponse.obj's `.text` rows are at the original's address
(25 were off). seq3 went 314 → 309 and strict byte-exact 16,182 → 16,210, with 0 lost and every 64-shift cwprobe map
identical. aud127 graded the drop **backed**, not steering: the header text is readable, and the original's holds and
mobile's reason for the line both support it. The DWARF can't show PC's own include line, so the evidence is the
absence of holds plus the model. That's the same kind as #4314's Pools.h drop from PedAttractor.h
([the PedGroup.h chain file](2026-11-28-0933-a-header-that-includes-another-only-for-an-in-class-body-puts-that-headers-copies-ahead-in-every-reader-so-moving-the-body-to-its-cpp-breaks-the-chain-and-places-the-copies.md)).
If the `.pch` held Placeable.h, the drop would be byte-neutral either way. Say in the header's comment why Android has
the line. #4319's comment gives the pointer-only reason and not the Serialize one (aud127's optional, byte-neutral nit).
