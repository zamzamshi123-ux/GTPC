# A DWARF pointer local is ruled out where PC reloads the member at every use after calls

Family: locals

**Symptom:** libGTASA's DWARF has a local holding a member pointer (`CPedIntelligence *pIntelligence =
pPed->GetPedIntelligence();`), its rows' columns fit uses through the local, and ours reads the member again at each
use. Adding the local changes the bytes.

**Try:** check PC's code before measuring forms. In `CCam::Process_FollowPed_SA` (522d40, Camera.cpp) the DWARF
declares `pIntelligence` at 3277 (in r4 from just after the `GetPad(0)` call), and 3295:40 (`= pIntelligence->
GetUsingParachute();`) and 3330:20 (`if(pIntelligence->GetTaskSwim())`) use it. PC reloads `[ebp+0x47c]`
(`m_pIntelligence`) at every one of its 16 uses, each after a call (the first at 522df1, after both `GetPad` calls); a
local set once at 3277 would be kept in a register or a slot, not read from the ped again. With the local added and used
only for `bIsParachuting`, FollowPed_SA differs from +51 and FollowCar_SA, Cam_TwoPlayer, CCam::Process and
CamControl move with Camera.cpp's count. lds4 (#3612) kept ours and listed it as cl-needs-ours on #3403:

```cpp
    bool bIsParachuting = pPed->GetPedIntelligence()->GetUsingParachute();
```

So PC's code says PC's text read the member at each use, whatever libGTASA's text had; aud7 (#3606) had found the
local from 3295:40's column, and the columns stay evidence only for libGTASA's text.
