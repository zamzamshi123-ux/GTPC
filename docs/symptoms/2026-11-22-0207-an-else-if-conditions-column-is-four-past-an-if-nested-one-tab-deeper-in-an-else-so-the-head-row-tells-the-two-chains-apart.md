# An `else if (` condition's column is four past an `if (` nested one tab deeper in an `else`, so the head row tells the two chains apart

Family: flow

**Symptom:** ours writes a chain as `else if (c)` where the original nested it as `else { if (c) ... }`, or the other
way round. clang gives the same rows for both except the columns, and cl 13 gives the same bytes, so PC's binary can't
choose. With tabs, an `else if (` at depth d puts its condition at column d+10, and an `if (` nested in the `else` sits
one tab deeper, putting its condition at d+6 (`if(` at d+5). brc measured each line as libGTASA's column less ours,
less what our indentation accounts for. An `else if` head at -4 or -5 was nested in the original, and a nested `if`
head at +3 or +4 was an `else if`. The rows of the chain's body come out one tab off too.

**Try:** rewrite the chain and run line-diff on it again (the r15c splice into Android's file). Land the rewrite only
if every row of the chain comes back to its depth and no other row moves. A body row as well as the head has to
confirm it. brc (#3775) did this over every mapped cl 13 function and changed 36 functions in 29 files, all with the
same bytes. 29 went from `else if` to `else { if }`. One is `CWanted::Update` (562c90): the condition row is 161:7, an
`if (` at depth 2, and the body rows are 163-165 (Wanted.cpp:92-100):

```cpp
    else
    {
        if (m_bTimeCounting)
        {
            CStats::SetNewRecordStat(LONGEST_CHASE_TIME, current_chase_time);
```

7 went the other way, `CDoor::Process` (6f4040, rows 138-142, door.cpp:119) and `CCollisionData::Copy` (40f120, 12 rows
-1 back to 0) among them:

```cpp
    else if (pVehicle->GetBaseVehicleType() == VEHICLE_TYPE_BOAT)
        m_fAngVel *= DOOR_DAMP_RATE_BOAT;
    else if (pVehicle->GetModelIndex() == MODEL_FIRELA)
```

The 128 other candidates stayed as they were. Either only the head's column backed them, or after the transform a body
row moved the wrong way, which means separate `if`s or some other structure. The new or removed `else` block also
renumbers the function statics declared after it, so their data rows need the new decorated names
([11-16-2352](2026-11-16-2352-a-new-block-renumbers-a-functions-static-locals-and-only-the-full-link-sees-it.md)).
brc's kit has `fm/brc/vt.py`, whose `analyse(text=...)` runs one function's line-diff on an edited copy of the text.
That makes it a quick splice test for any text transform.
