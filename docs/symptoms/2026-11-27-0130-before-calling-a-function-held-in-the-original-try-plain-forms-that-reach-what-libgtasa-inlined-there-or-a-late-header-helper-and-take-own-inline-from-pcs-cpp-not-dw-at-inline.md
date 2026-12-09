# Before calling a function held in the original, try plain forms that reach what libGTASA inlined there or a late header helper, and take "own inline" from PC's .cpp, not DW_AT_inline

Family: calls

**Symptom:** `link7.py --compare` lists a function out of place, it's late in the original, nothing in ours holds it,
and its pass-mates are defined on both sides of it, so the census calls it "held in the original, no lever"
([11-26-1812's census](2026-11-26-1812-a-function-the-original-also-held-with-pass-mates-on-both-sides-in-our-order-and-libgtasas-has-no-definition-order-lever.md)).
hla (#4215) and hlb (#4219) found plain levers for several of them.

**Try:** these, in this order.

1. **The inlines libGTASA has in that function.** carctrl's three boat steerers (SteerAIBoatWithPhysicsHeadingForTarget,
   ...AttackingPlayer and ...CirclingPlayer) wrote Android's `CVector(x, y, 0)` as Magnitude2D (mth's RV notes). libGTASA inlines
   CVector::Magnitude there (libGTASA's carctrl.cpp 9920, 10013, 10120). Main's carctrl.cpp:7286-7288, :7357-7359 and
   :7446-7448:

   ```cpp
   SpeedVector = pBoat->GetMoveSpeed();
   SpeedVector.z = 0.0f;
   Speed = SpeedVector.Magnitude() * 60.0f;
   ```

   That gives Magnitude2D's bytes, and the functions now wait on Magnitude's late copy as the original's do
   ([Magnitude's hold](2026-11-26-1812-the-original-held-cvector-magnitude-too-its-only-copy-4082c0-is-late-in-streamings-run-so-freeing-it-would-misplace-its-110-callers.md)).
   carctrl 2 to 0. aud93: it fits libGTASA's assignment rows exactly (col 14 only), while Android's form has extra .x/.y
   rows; under r15c Magnitude2D is another size and the wrong inline. SpeedVector is a by-value local, unread after.
2. **A header helper whose copy is late.** streaming's RemoveLeastUsedTxds called `RemoveModel(index +
   RESOURCE_ID_TXD)`. `RemoveTxd(index)` (main's Streaming.h:214) is the same call, and its copy (40c180) is late, so
   the function waits as the original's does (main's streaming.cpp:2513-2515). Its sibling RemoveUnusedTxds already uses
   it (:2303). streaming 1 to 0. RemoveLeastUsedTxds is PC-only, so PC's own copy is the evidence.
3. **The `.cpp`'s own inline definitions.** WaterLevel's RenderWakeSegment inlines the `.cpp`'s own `inline`
   RenderAndEmptyRenderBuffer, so it waits when that is defined after it. In libGTASA's order (RenderBoatWakes :4562,
   RenderWakeSegment :4723, RenderAndEmptyRenderBuffer :4984, ChangeWaterConfiguration :5019; main's
   WaterLevel.cpp:2626, :2751 and :2860), both come out in place: WaterLevel 2 to 0, a pure reorder (aud93). A census
   that counts "bracketed in both orders" has to count those own inlines.
4. **A base's implicit members, by the header's class order** (hlb, #4219, merged; audit aud95 pending): see
   [11-27-0130's first child](2026-11-27-0130-the-first-child-constructor-a-unit-parses-is-the-first-user-of-the-bases-implicit-destructor-so-the-originals-late-copies-give-the-headers-class-order.md).

**"Own inline" comes from PC's `.cpp`** (aud93's correction to hla's rule). hla's `cuinl.py` flags libGTASA subprograms
with DW_AT_inline. clang sets that (DW_INL_inlined) on *any* function with inlined instances, not on the `inline`
keyword: libGTASA's RenderFlatWaterTriangle, GetGroundLevel and HandleBeachToysStuff have it and are GLOBAL. The keyword
shows as a WEAK (linkonce_odr) copy in libGTASA, or none (FindWaveMultiplierFromDistToCam). RenderAndEmptyRenderBuffer's
libGTASA copy (0x597cf0) is a strong GLOBAL, so libGTASA's text had no `inline` there. PC's `inline` (since #1086) is
backed by PC's own copy at 6e7680, as game units build without /Ob2.

**Not every census entry is H** (hlb):
- loadingscreen's StartFading is a P: our RenderSplash waits on `??0CRect` (pcw's gap, 15863 bytes), DisplayNextSplash,
  which calls it, waits behind it, and StartFading follows. Dropping that call (a diagnostic) puts both in place.
- Wanted's WorkOutPolicePresence is in the original's *first* pass, though libGTASA's text inlines
  `CPool<CPed>::GetSize`/GetSlot (template members, emitted at the unit's end) and Magnitude. GTASA_PCH=0 gives the same.
  So the original had them compiled before it. It's a counterexample to Magnitude's game-wide hold and an open
  question for template members (perhaps the original's PCH instantiated CPool's).
- AEWeather's AddAudioEvent, TaskAnims' `~CTaskComplexPlayHandSignalAnim`, replay's five and fxSystem's
  `~FxSystem_c` stay as they were, with hlb's checks on #3750 (7207252353).

**Update (w7, 2026-11-27):** WorkOutPolicePresence isn't a counterexample. In libGTASA's definition order it is in the
original's second pass, held by CPool's templates and Magnitude as ours is, and the original's CPool<CPed,CCopPed>
copies are in streaming.cpp's unit-end batch, so its PCH instantiated nothing: see
[11-27-0447](2026-11-27-0447-libgtasas-definition-order-gives-wanteds-whole-emission-run-pass-by-pass-the-originals-cpool-templates-are-in-streamings-unit-end-batch-and-one-function-stays-unexplained.md).
