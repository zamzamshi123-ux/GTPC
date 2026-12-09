# solo30: carai.cpp's and Camera.cpp's large drafts

Taken (#24, #26): `CCarAI::UpdateCarAI` (41da30), `CCam::Process_M16_1stPerson` (5105c0), `CCam::Process_AttachedCam`
(512b10), `CCam::Process_DW_BirdyCam` (51b850) and `CCamera::CamControl` (527fa0), ranked by the masked sequence diff
(`MASK=1 SCALED=1`): AttachedCam 4 hunks of 6 instructions, BirdyCam 6 of 5/14, M16 9 of 16/14, UpdateCarAI 29 of 172/72
(all but 6 hunks are the jump tables' relocations past its end), CamControl 84 of 119.

## What was done

- CamControl: the car garage block's `pDoor1`/`pDoor2` are left unset. Nothing in the original stores to their slots
  (`[esp+74h]`, `[esp+78h]`) before `FindDoorsWithGarage`, and its zero register goes with that, as the original has none
  (`test ecx, ecx`). The count gets worse (84 hunks of 119 to 116 of 178), all of it which constants get registers: the
  original keeps 0x12, 2 and 6 in ebp, ebx and edi, and we now have 6 and 3 (and 1 early). Kept, as it's what the asm
  says. Android's DWARF `DistanceCarToDoorOne/Two` are declared as it has them (no code change).
- Tried and noted in the comments: AttachedCam's tiltAngle declared and assigned on two lines, as the DWARF has it (no
  change); CamControl's CenterOfGarage copy moved into the zone arm (loses the pointer worked out ahead of the branch,
  86 hunks) and Android's `PlayerPosition` form (the same code as ours).

## What was learned

- The DWARF's statics (BirdyCam's) don't carry PC's: PC's own statics, read off the .data layout (laid out in reverse
  of their declarations, toOtherScale lowest), are what the draft already declares, with no `distToAcceptLampPostsBirdy`.
- None of the five has a structural difference left that the bytes or the debug info decide. M16 and AttachedCam are
  C2's temporary numbering, UpdateCarAI the GetPosition() pairing in its Sqrt distances (the same), BirdyCam the frame,
  and CamControl the constant registers and the live ranges that follow them.

## Next

CamControl's constants: what gives 0x12 (six references, `ReqMode = MODE_CAM_ON_A_STRING` and its compares) a register
over 3 in the original. The allocator log has the ranges but not which constant each `tv` is; `il-dump.py` may say.
