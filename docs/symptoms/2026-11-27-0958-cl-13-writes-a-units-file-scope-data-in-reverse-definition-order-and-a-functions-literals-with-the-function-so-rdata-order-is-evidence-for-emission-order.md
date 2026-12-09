# cl 13 writes a unit's file-scope data in reverse definition order and a function's literals with the function, so `.rdata` order is evidence for emission order

Family: data

**Symptom:** LINK 7's `.rdata` has an object's data in another order than the original's, with every symbol's bytes
right: 89.58% in place on 2a48fd971, 0x77f1 bytes off, 310 of 332 objects laid out as the original's. ld places each
row at its address, so build.py doesn't see it, and `--emulate-order` puts all of it in place.

**Try:** order the definitions by rdl's model (2026-11-27, #4242; logging cl 13 compiles of each unit on the build's
`.pch` and variants, zsrv's scratch `fm/rdl/kit/lg.sh` with NOPCH=1 and TEXTPCH=1):

- **File-scope data comes out in reverse definition order.** Each section of a unit's file-scope data (`.data`, the
  one plain `.rdata` section of its static consts, the COMDATs of selectany GUIDs and of a table's strings) comes into
  the object when its last-defined member is reached, so the last-defined comes first. Inside the plain `.rdata`
  section the constants stay in definition order
  ([11-21-0118](2026-11-21-0118-cl-writes-a-files-own-rdata-constants-in-definition-order-so-define-them-as-one-block-in-the-originals-order.md)),
  or more exactly first-declaration order, as an `extern` declaration ahead of the definitions moves a constant to
  the front
  ([11-27-0958](2026-11-27-0958-three-identical-unread-tables-in-three-units-data-are-a-headers-static-table-and-cl-13-writes-a-units-constants-in-first-declaration-order.md)).
  This is
  [11-23-0222](2026-11-23-0222-a-guid-runs-order-tells-the-sdk-version-and-what-came-before-it-and-a-plain-rdata-section-comes-where-its-last-defined-member-is.md)'s
  section rule in general.
- **A function's literals and statics come out with the function**, after all of that, so they follow `.text`
  emission order: sorting an object's `.rdata` sections by the original's address of the first function that refers
  to each gives the original's order in 13 objects (`kit/pred.py OBJ`).
- **A constant resident in the `.pch` pulls its plain `.rdata` section ahead of the unit's own data.** Radar.obj's
  header-constant block comes ahead of RadarBlipSpriteFilenames' 62 strings, where the original has it after them
  (86695c), 0x353 bytes off. Of the block's four constants only COLMISSIONMARKER (specialfx.h) is precompiled, and
  Radar.cpp compiled with precompiled.h as text, or with no precompiled header, gives the original's order. That's new
  evidence for #4010: the original didn't precompile specialfx.h's COLMISSION constants. It's a tools/PCH matter.

**#4242's four units (0x477 bytes, `.rdata` in place 89.58% → 89.97%, same bytes):**

| unit | was | now (main's) |
|-|-|-|
| CustomBuildingDNPipeline.cpp | MAX_HORIZ_MOUSE_ACCEL defined before d3dx9.h's 53 selectany GUIDs, so its section came after them | Camera.h included after d3dx9.h (CustomBuildingDNPipeline.cpp:16-20), and MAX_HORIZ_MOUSE_ACCEL is at 86bb3c ahead of the GUIDs |
| Init_overlay.cpp | WeaponFilenames defined after the named constants, so its `.data` and 12 strings came out ahead of them | WeaponFilenames first (Init_overlay.cpp:130-138), as libGTASA's relative order (libGTASA's Init_overlay.cpp:1795, against :3937/:3939 for MIN_REAL_GROUND_DIST and INIT_TARGET_ZM_CLOSE_IN). The constants can't move further: LoadHandlingData's 5bd830 has no downward room (4 bytes measured). Init_overlay's room went -0..+32 → -14..+32 |
| CutsceneObject.cpp | a file-scope `aWantedCsVehicles` ahead of the vtable | FixCutsceneVehiclePipe's static `WantedCsVehiclesHashNames` (CutsceneObject.cpp:53; libGTASA's DWARF has it as that function's third static, libGTASA's CutsceneObject.cpp:101) |
| PedIK.cpp | 18 TweakFloats as function statics, in another order | file scope (PedIK.cpp:274-277 and 324-337), where libGTASA's DWARF has them (libGTASA's PedIK.cpp:361-364, :409-426); PedIK.csv's 19 rows became one 84-byte row |

**Literal order is evidence for function emission order** (uk3, #3750 7212303090). AECollisionAudioEntity's own
literals in the original are UpdateLoopingCollisionSound's (`3faaaaab`, `3e2aaaab`), then ReportWaterSplash(CPhysical
*)'s (`c1900000` and `3fd55555`, -18 and 1/0.6), then PlayBulletHitCollisionSound's (`3bb60b61`, 1/180). LINK on ours
has PlayBulletHit's ahead of ReportWaterSplash's. So the original compiled ReportWaterSplash before PlayBulletHit, as
its `.text` (4dae40) says, and it was held as ours is, by CVector::Magnitude, which libGTASA inlines there (libGTASA's
DWARF call_line 532): `CMaths::Sqrt(m_vecMoveSpeed.MagnitudeSqr())` gives 0 of 19 with the same bytes, but isn't
backed. What the original had and ours lacks is a hold on PlayBulletHitCollisionSound. The same check fails where a
unit has no literals of its own: StencilShadows' `__real@`s are all shared, so its order can't be read that way.

**Offsets that cancel** (rdl's census on #3736 7214809565). About 90% of the bytes off come from one object.
EventHandler.obj's `??_7CEventLeaderExitedCarAsDriver` (0x44 bytes, 8-aligned) comes out with its constructor's copy
(main's Events.h:1292, an in-class `{}`), which the original has at 4b8300, ahead of the five task constructors
(4b8670-4b8a00), and ours at 4b89a0, after them. That gives 4 bytes of padding at 85b984 and +8 from the double at
85ba68, a band over 47 objects (AEVehicleAudioEntity 0x227c, AnimManagerData 0x2277, ...). AEWeatherAudioEntity.obj
partly cancels it with -4: AddAudioEvent's 0.35636 (`3eb674d2`) comes first (AddAudioEvent 506800 is one of the
original's own holds), and in UpdateParameters (505a00) the thunder branch's 0.25 (a double) and 0.0375 come before
the city noise's 1.75 and 1/0.95, where the original has the city noise's first. Measured with `kit/rlink.py` (LINK 7's
real link with only the named objects' `.rdata` reordered):

| `.rdata` in place | |
|-|-|
| main (2a48fd971) | 89.58% |
| EventHandler's in the original's order alone | **24.44%** |
| EventHandler's and AEWeather's | 99.32% |
| every object's | 99.66% (the last 0x3e8 are `.xdata$x` EH tables in 8 objects, which follow their functions) |

So never move EventHandler's LeaderExitedCarAsDriver copy alone: it needs a hold for AddAudioEvent too, or a form that
leaves an odd number of 4-byte literals ahead of UpdateParameters' double
([11-27-0958](2026-11-27-0958-two-wrong-offsets-that-cancel-pass-bytes-in-place-so-measure-link-7-per-commit-and-expect-a-right-fix-to-look-like-a-regression.md)).
A lead for UpdateParameters: Android's text is a switch (THUNDER, WIND, CITY_NOISE), PC's an if-chain with a shared
tail, and the same bytes come out either way. Kit: zsrv's scratch `fm/rdl/kit/` (rsec.py, pred.py, rlink.py) and
`fm/uk3/kit/secord.py OBJ` (an object's `.text` sections in table order with the original's addresses).

**Update (2026-11-27, aew):** inside one function the literals it's first to use come out in *descending* order of
their first reference in its code (5,769 of 5,775 adjacent pairs over 476 objects). So UpdateParameters' "thunder
branch's literals before the city noise's" above is an ascending reading: UpdateParameters' own order is the
original's, and AEWeather is off only because AddAudioEvent is emitted first and takes the shared 0.25 and 0.0375
(class (a), no lever). The switch lead doesn't hold either: Android's switch gives a jump table and 0xe58 bytes
against 0xe00. With both objects in the original's order `.rdata` is 99.34% on d9ebb717a
([11-27-1301](2026-11-27-1301-inside-one-function-cl-13-writes-its-new-literals-in-descending-order-of-first-reference-so-aeweathers-rdata-is-function-order-not-literal-order.md)).
