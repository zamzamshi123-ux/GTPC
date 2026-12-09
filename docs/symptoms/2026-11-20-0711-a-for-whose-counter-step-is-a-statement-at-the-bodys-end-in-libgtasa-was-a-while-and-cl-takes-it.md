# A `for` whose counter step libGTASA has as a statement at the body's end was a `while`, and cl 13 takes it

Family: loops

**Symptom:** our text (and Android's) has `for (...; i++)` or `for (; i > 0; i--)`, and libGTASA's rows put the
counter step (`adds`/`subs rN, #imm`) on a line of its own at the end of the body, with only the loop keyword's column
on the header line.

**Try:** write a `while` with the step as the body's last statement. r15c gives a header `i++` its `++`'s column on the
header line ([11-20-0415](2026-11-20-0415-a-loop-step-at-the-keywords-column-is-two-body-steps-merged-not-a-header-increment.md)),
so a step on its own line rules the header increment out. lps (#3555) classified 2711 of our loops by where libGTASA's
step sits: 887 header steps under our `for`, 226 body steps under our `while`, and 9 `for`s whose step is a statement on
an unmapped body line. 7 of those became `while`s with the same bytes: `CTheScripts::AddToWaitingForScriptBrainArray`
and `ProcessWaitingForScriptBrainArray`, `CPathFind::GeneratePedCreationCoors_Interior`,
`CControllerConfigManager::ResetSettingOrder`, `CEventEditableResponse::ComputeResponseTaskType`,
`CTaskAllocatorKillThreatsBasic::ComputeClosestPeds` and `CBoat::AddWakePoint` (1521:5 the step, 1516:3 the test):

```cpp
// a while, not Android's for: libGTASA has the step on its own line at the body's end (1521:5), the test
// at 1516:3
while (i > 0)
{
    m_vecWakeCoords[i] = m_vecWakeCoords[i - 1];
    m_fWakePtCounters[i] = m_fWakePtCounters[i - 1];
    m_fWakeBoatSpeed[i] = m_fWakeBoatSpeed[i - 1];
    i--;
}
```

After the edits line-diff gives every new header the keyword's column only, and our step's line maps onto libGTASA's.
Android's text has the header step in all eight, so the rows contradict it there, as in #3546's DrawTriPlants. The
eighth, `CPathFind::GeneratePedCreationCoors` (44e790, step 2777:8, test 2671:2), was 2 bytes off at +214 under cl both
as a `while` and as a step-less `for`, so ours stays (listed on #3403). Add/sub rows at body depth that aren't the
counter (Interior_c::FurnishLounge's) and pointer walks (`pList = pList->pNext`) aren't this pattern.
