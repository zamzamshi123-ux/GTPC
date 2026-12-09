# libGTASA records no include order, so the original's copy order is the evidence: a header pair wrong in every unit is an include inside a header, and in one unit a .cpp include

Family: calls

**Symptom:** an object's copies of two headers' inlines come out in the other order from the original's, though each
header's own copies are in order (cpo's census class b2, 268 copies on e7ada0d62). Since cl 13 writes a copy where
its body is parsed
([11-27-0958](2026-11-27-0958-cl-13-writes-an-inlines-copy-where-its-body-is-parsed-so-definition-order-decides-and-every-called-inline-gets-one.md)),
that's include order. But which include, and on what evidence?

**Try:** compare header pairs across every unit, and don't look for the order in libGTASA.

- **libGTASA has no include order.** Its `.debug_macinfo` (0x2da bytes) is all zeros, one terminator per CU, so no
  start_file records (it wasn't built with `-g3`; aud103). A CU's line-table file list is in first-reference order,
  not include order: EventHandler.cpp's starts EventHandler.h, TaskTimer.h, Endianness.h, WeaponInfo.h,
  EventHandler.cpp, TaskSeekEntity.h (cp2). And decl_lines don't settle it either: libGTASA's Entity.h has TweakFloat
  at :23, so 22 lines at the top, and gaps after the class at :352-416 and :432-511, so the includes fit at either
  end.
- **pairs.py** (cp2, zsrv's scratch `fm/cp2/kit/pairs.py`) lists, for each pair of headers whose copies two or more
  objects keep, the original's order against ours in each object. A pair the original has the other way round in
  every unit is an include inside a header; one that differs in a single unit is that .cpp's include list. `hseq.py
  OBJ` shows one object's run, the original's order with our index, header and cause.
- **Discount copies that aren't order evidence.** A copy written after own functions in both builds is a hold
  (carctrl's CModelInfo::GetColModel 424200, after 37 own functions; Collision's `CColLine::CColLine()` 414d60, after
  21), and a precompiled copy can merge in anywhere by offset (streaming's GetBoundingBox). aud103 re-ran both tools
  on main and on #4239 and dropped those.

**#4239 (cp2), four moves, same bytes:**

| move | backing | seq3 |
|-|-|-|
| Entity.h includes ModelInfo.h, BaseModelInfo.h and ColModel.h at its top (main's Entity.h:12-19), where Android's Entity.h has them after the class | copies only: BaseModelInfo's ahead of CEntity's in 6 of 6 units (Building 403d90/403da0 ahead of 403db0, Renderer 553100 ahead of 553110, FileLoader 536ee0-536f00 ahead of 536f10, Entity, IplStore, streaming), ColModel's in 7 of 7, and Camera.h's (which BaseModelInfo.h includes) in 4 units | 1,050 → 1,038 alone |
| Events.h includes PedGroup.h after its classes (main's Events.h:1964-1967) | Android's Events.h:2233, and the copies in 5 of 5 units (PedGroup.obj 5f6180 then 5f6420, Events.obj 4abc60 then 4abf70, script8.obj 48e1c0 then 48e350, entryexits.obj 43e1e0 then 43e2d0) | PedGroup.obj 21 → 6 |
| FileLoader_overlay.cpp's model info headers as the copies run (main's FileLoader_overlay.cpp:28-36: Atomic 5b32f0-5b3410, Time 5b3430/5b3440, Clump 5b3450/5b3470, Vehicle 5b3490-5b3570, Ped 5b3580-5b3640) | copies only | 16 → 3 |
| CarFXRenderer.cpp includes VehicleModelInfo.h right after CarFXRenderer.h (main's CarFXRenderer.cpp:2-5) | copies only: GetDirtMaterial 5d5a90 ahead of the precompiled SetEnvMapLightingMult/GetEnvMapLightingMult 5d5aa0/5d5ab0, so less of the unit's own IL came before it than their `.pch` offset (lrs's lead from #4197) | 1 → 0 |

seq3 1,045 → 1,002 measured fresh by aud103 (cp2 had 1,050 → 1,007 on its base), objects at the original's address
719 → 721, `.text` in place 90.26% → 90.27%, pairs.py 37 header-pair verdicts wrong → right and 2 right → wrong,
both discounted above or a lead (PedGroup.obj's `CPedTaskPair::CPedTaskPair()` 5f6150: the original parsed
PedAttractor.h ahead of Events.h's classes, and ours reaches it only through PedGroup.h at Events.h's end).

**The Entity.h case and its caveat.** It's the first time copy order alone overrides a header-internal include, and
against Android's text. aud103 found why Android's text isn't evidence there: Android's Entity.h moved the includes
after the class in its commit "Write CEntity's inline functions", to give GetBoundRadius a complete CModelInfo, and
the same file has IsInCurrentArea, IsInArea, GetRwMatrix and UpdateRwMatrix in the class where libGTASA defines them
after it (libGTASA's Entity.h:417, :427, :526, :538). #4190 (merged with no discussion) had moved .cpp include lists
on copy order alone, so this follows it. Whether the precedent extends to an include inside a header is the
maintainer's to confirm (aud103, #3750 7214913140). GetBoundRadius stays defined after the class (main's
Entity.h:279), where libGTASA's DWARF puts its definition (libGTASA's Entity.h:512; its declaration is :258). Its
in-class comment (main's Entity.h:206) said "needs CModelInfo", which #4239 made false; #4243 (aud103) now gives
libGTASA's line as the reason.

**The precompiled merge offset (IplStore).** IplStore.obj went 25 → 29 with #4239. The original's run is
BaseModelInfo ×1, Entity ×10, ..., then 8 precompiled Streaming.h copies. #4239 gets BaseModelInfo ahead of Entity,
but Entity.h's top includes bring ModelInfo.h, BaseModelInfo.h and through it Camera.h's IL ahead of CEntity, and
IplStore.cpp reaches Entity.h through Building.h (its line 3) before its own Camera.h (line 6). That puts CEntity's 10
records past the offset where Streaming.h's precompiled copies merge in
([11-26-1438](2026-11-26-1438-the-originals-precompiled-inline-copies-fit-one-pch-order-but-ours-cant-take-all-of-it-because-our-units-il-is-shorter.md)).
So it says how much IL came before CEntity in the original's unit, not what the include order was. #4239 also moved
TaskPolice's room from -15..+32 to -6..+32 (68dc60's one-gap map from -16 to -7), which cp2's "rooms identical" had
missed for want of a base measure.

Not landed: PedIntelligence.h and TaskAttack.h after Events.h's classes (copies back it in 7 of 9 units, the biggest
b2 class left) moves TaskPolice 68dc60 CreateFirstSubTask by 4 bytes, as it renumbers CPedIntelligence's symbols in
that function's key set. Vehicle.h's VehicleModelInfo.h at the tail changed no object's seq3, so the original's
CVehicleModelInfo copies (later still in Automobile, carai, script10, script12 and Vehicle) look like .cpp includes.
