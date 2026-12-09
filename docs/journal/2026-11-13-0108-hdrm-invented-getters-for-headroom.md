# hdrm: invented getters in Camera.cpp's headers, and how much room dropping them buys

**Found.** I listed every inline whose name isn't in the same-named Android header or .cpp. There are 20 invented getters
in the headers Camera.cpp includes: AnimBlendAssociation.h (12 in CAnimBlendAssociation, 3 in
CAnimBlendStaticAssociation), WeaponInfo.h (GetCanAim, GetOnlyFreeAim, GetFirstPerson, GetHeavy, plus GetAimWithArm,
which only Camera.cpp reads, and agents can't edit Camera.cpp) and PedIntelligence.h (GetEventGroup). Pad.h's
LeftShockJustDown/CircleJustDown are named by accepted copy rows, so they stay. Outside Camera.cpp's headers:
CFileMgr::GetDirName and CStreaming::RequestTxd.

**Checked.** All 20 call-site swaps to Android's form match (try-func on every unit that uses them, 0 failed):
`IsFlagSet(ASSOC_...)` or `IsFlagSet(ABA_FLAG_...)`, whichever Android writes at each site, `IsFlagSet(0x800)`,
`IsWeaponFlagSet(WEAPONINFO_...)` (PlayerControlZeldaWeapon 687c20 included) and
`RemoveInvalidEvents(true)`/`ReorganiseEvents()` for GetEventGroup.

**Dropped: only two.** Each getter is 3 symbols, and freed symbols wrap mod 64 (symptom 0108). First on main 4dedafdc9,
keeping 9 and dropping 11 was the best choice: Camera.cpp went from 6 up / 5 down to 14 / 3. Then #2100 re-centred Camera.cpp
itself (21 / 7), and after that the same 11 broke both of its functions. A sweep of how many getters to keep in the header
showed that only dropping 0, 1, 2, 6 or 7 keeps Camera.cpp. So this PR drops IsDeleteFadedOut and IsFadeOutWhenDone, whose
only uses are in CAnimBlendAssociation::UpdateTime/UpdateBlend. The other 18 are a reserve. A PR that adds declarations to
these headers can drop one getter for every 3 symbols it adds and stay where it was, and the swap is already known to
match. AnimBlendAssociation.h gains Android's macro names for 0x40, 0x80, 0x400 and 0x2000, for those swaps. Macros cost
nothing.

Pads re-tuned: PedGroup main's + 6 (36 -> 42 on f282ce181, still one bucket), Stats D0-D14 -> D0-D18, Init_overlay 5 ->
none (27 up / 28 down), train.cpp's #1204 pad 1 -> 38 (6f8170 has one bad count; now 31 / 31). Camera.cpp gained a third
count-fragile function with #2106: Process_DW_HeliChaseCam (51a740), 4 up / 8 down on main, 10 / 2 here. Headroom numbers before and after are in the PR. Scripts: .wt/hdrm/build/hdrm/ (inv3.py lists invented
inlines per header, sweepall.sh sweeps the eight count-fragile functions).
