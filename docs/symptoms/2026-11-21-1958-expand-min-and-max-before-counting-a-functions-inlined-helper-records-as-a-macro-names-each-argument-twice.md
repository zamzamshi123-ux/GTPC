# Expand MIN and MAX before counting a function's inlined helper records, as a macro names each argument twice

Family: calls

**Symptom:** you count libGTASA's inlined-call records for a helper (`Magnitude`, `DotProduct`, `CMaths::Sqrt`, ...)
against the calls in our text, and libGTASA has more of them than our line shows, though the line fits the rows.
All four `SetupSuspensionLines` (CAutomobile 6a65d0, CBike 6b89b0, CMonsterTruck 6c7fb0, CTrailer 6cf1a0) have three
Magnitude records where ours writes two calls:

```cpp
float fMaxDist = MAX(colModel.GetBoundBox().m_vecMin.Magnitude(), colModel.GetBoundBox().m_vecMax.Magnitude());
```

**Try:** expand our `MIN`/`MAX`/`ABS` macros before counting (mth, #3730, `fm/mth/bin/expand.py`). `MAX(a, b)` is
`(((a) > (b)) ? (a) : (b))` (Maths.h:21), so each call in an argument is written twice, and clang keeps a record for
more than one copy. Expanded, the count fits, and the four functions stay as they are (Automobile.cpp:3238,
Bike.cpp:365, MonsterTruck.cpp:156, Trailer.cpp:416). Expanding first also took the macro double counts out of set's
accessor sweep (#3742: the cheat and pickups `GetWantedLevel`, Sunbathe's `GetTimeLeft`). After that, a gap that's left
is a real lead: mth found GrabPhone's 2D sum
([11-21-1958](2026-11-21-1958-a-sqrt-record-with-no-magnitude-record-and-no-row-for-z-is-a-2d-sum-written-out.md)),
`CGeneral::GetRandomNumberInRange(0.0f, 1.0f)` in `DamageCarBonnet` (653cf0, inlined at 1029;
TaskCollisionResponse.cpp:461) and the DWARF's `CVector n` with FromMultiply and `+=` in `AddNormalToMoveDir`
(654c30, 1835-1838), all the same bytes.

Records are only a lower bound the other way
([11-19-2311](2026-11-19-2311-libgtasas-inlined-call-records-name-the-helper-the-original-called-and-none-for-an-accessor-is-a-direct-read.md)),
and a record for `CMaths::Min`/`Max` where ours has the macro isn't always a change cl takes. Camera.cpp's
Process_FollowCar_SA (5245b0, three sites) and Process_FollowPed_SA (522d40, five) inline CMaths::Min/Max, but the
CMaths form changes how the code before the clamp is scheduled (5245b0 0x11 bytes shorter at 4328; at 3500 it also
moves 5245b0, `Process` and `CamControl`), and the caps are tests in PC where libGTASA has `Max(Min(...))`. They
stay as they were, with RV notes (Camera.cpp:11008-11014, 10922-10944). GetBeatInfo (4d8fa0) clamps an int where
libGTASA's CMaths::Max (1364) is Android's float form (AEAudioHardwarePC.cpp:535).
