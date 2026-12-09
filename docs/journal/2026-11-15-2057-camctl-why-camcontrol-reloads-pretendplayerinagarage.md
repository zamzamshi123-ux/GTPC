# 2026-11-15: why CamControl reloads PretendPlayerInAGarage at each garage test (camctl)

**Asked.** 527fa0 `CCamera::CamControl` (655 masked) is Camera.cpp's biggest draft and holds the stubs 509860, 509880,
509890 and 5098e0. #2635 traced its frame gap to PretendPlayerInAGarage, which the original reloads from [esp+11h] at
each garage test where ours keeps it in bl. Find why.

**Found.** It's a plain local that cl 13 spilled whole:

- one slot and one `= false` store; 3 stores and 10 reads in both the original and ours (Android has an 11th read,
  `!m_bPlayerIsInGarage || !PretendPlayerInAGarage`, which PC doesn't have);
- libGTASA's DWARF: plain `bool`, location list of const values (0, then 1), so not volatile and its address never
  escapes in Android's text;
- an escaping local gives one hoisted load for the ped section's first two tests (measured, `if (0)` probe), not the
  original's load per test; volatile is 755 masked; both probes were measured only, not kept;
- Steam's VC10 copy keeps the flag in memory, and VC10 does the same with our text, so Steam can't tell.

The reloads therefore follow from colouring: our flag's ped piece gets ebx because it's the one register left there,
and in the original ebx still holds constant 2 (reloaded at 528a64 after the car garage's SetCamPositionForFixedMode,
coalesced with DoorWeAreUnder). That goes back to the constants gap already noted (0x12/2/6 in ebp/ebx/edi from 5280a8;
ours drops all three as immediates in the first round). Symptom: 2026-11-15-2056.

**Not changed.** Android's remaining ped-garage text (`float GroundZ = 0.0f`, the car block's GroundZ/HeightUp locals,
the pDoor2 arm's dead GetPosition()) gives identical bytes. line-diff, with line-diff-fixup, gives 0.62 similarity:
the car garage block and the zoom/aim code are PC-only, so the rows can't choose forms there. No code change, so the
four stubs stay in asm.

**Scratch:** .wt/camctl/build/cc (rv.py variant runner, s1.py/s2.py specs, cc_colour0.log colour log, steam.s, fx/).
