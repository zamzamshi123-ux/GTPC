# 2026-11-22: #3751 (pcb) CPools::Save/Load inline: every route for PedGroup.cpp's count, none landed

**Done:** the four routes the maintainer listed were measured, on main 7da0de65e with inl3's move applied (in-class
bodies in Pools.h, rows moved to GenericGameStorage_overlap.csv). Nothing was changed.

`count-windows.py --shifts -32:31` with the move in: 5f8180 matches only at -9..-4, and 5bd830 at -32..-6, -4 and
+10..+31. The other 17 fragile functions match at 0. Their windows are in the scratch map
(`AEPoliceScannerAudioEntity` 4e6f60 -22..-15, 0..+12, +21..+26; Camera 51a740 -19..-17, -12..0, +21..+28; Stats
55a780 scattered; StencilShadows 710d50 -32..-27, -12..+12, +27..+31; the rest wide). So the payment has to be 55..60,
or -4..-9, at PedGroup.cpp's key (CTaskComplexSequence's constructor), and 52..58 or 60 at Init_overlay.cpp's.

1. **Backed removals.** None. The files PedGroup.cpp reads before its key are Android's set plus one, Core/Stats.h,
   which Vehicle.h includes for ReduceVehicleDamage's body. That body is there because Automobile.cpp inlines it, so
   the include stays. header-pool's `drop` rows ahead of the key are bitfields, pads and placeholders (layout), or
   FAKEMATCH #3258's AnimBlendSequence.h members (needed for bytes). There's no duplicate or invented declaration.
   No enum casts of literals were found in header inlines either.
2. **Include order.** No help. Android's PedGroup.cpp includes Pools.h directly (line 31), ahead of TaskBasic.h (line
   40), as ours does (28 and 37). The include walk puts Pools.h ahead of TaskBasic.h in both trees: Android 148 and
   154, ours 59 and 100. Ours reaches it earlier through PedAttractor.h, whose Android copy doesn't include Pools.h,
   but the symbols ahead of the key are the same either way. Init_overlay.cpp includes Pools.h itself.
3. **Placement in Pools.h.** In-class bodies cost +4 at both keys. Out-of-class `inline` definitions after the class
   cost +6, and `static inline` declarations with them cost +6 too. inl3's `&&` form costs +2, but its bytes differ.
   Moving CTaskComplexSequence's data members ahead of its constructor, as Android's TaskBasic.h has them, is +6 at
   PedGroup.cpp's key alone, since the count is unchanged. That lever doesn't close the gap either.
4. **Backed classes and declarations.** An exhaustive search over 17 curated groups of PC-plausible adds ahead of
   PedGroup.cpp's key found no subset that keeps every fragile unit in its window. The groups were VehiclePartPosn's
   18 missing enumerators, VehicleColourCBData, the GetEditableMaterialListCB pair, sAirStripStruct,
   SetRadarMarkerState, fxSystem's two getters, VisibilityPlugins' two, Vehicle.h's seven functions, CPedGroups' and
   CDecisionMakerTypes' Save/Load, CanAllowMissionReplay, GetDriverViewMult, GetUnusedTaskCount, the ABORT_PRIORITY
   enum, TaskAttack.h's getters, and the member order. This counts each unit as reading every header ahead of its key.
   The near misses each fail one unit:
   - VehiclePartPosn + VehicleColourCBData + GetEditableMaterialListCB + sAirStripStruct + Vehicle.h's functions give
     PedGroup 58 and Init 58, but StencilShadows 47;
   - with TaskAttack.h in place of Vehicle.h's functions, AEPoliceScannerAudioEntity is at 39.

   The only headers StencilShadows.cpp reads alone are Sprite.h, which open #3792 changes, and ColTriangle.h (3).
   Solutions do exist in the pool as header-pool prints it. They need ModelIndices.h's `MI_*` names, or the 4-argument
   AddDecisionMaker and LoadDecisionMaker, and those aren't PC's
   ([symptom](../symptoms/2026-11-22-0559-header-pools-adds-include-mobile-arities-and-pc-globals-under-binary-names.md)).

**Decided:** not landed. A backed payment would touch eight or more headers and every fragile unit, and it still needs
one unit-specific top-up that nothing backed provides.

**Next:** two things could help. One is a source for StencilShadows.cpp's +5..+29 or AEPoliceScannerAudioEntity.cpp's
top-up (Sprite.h once #3792 is in, the audio headers). The other is a backed Init_overlay/PedGroup-only group larger
than Radar.h's 14.
