# cam51: why Process_DW_CamManCam flips on unrelated declarations

Task: find what makes `CCam::Process_DW_CamManCam` (51b120) depend on declarations in Vehicle.h, Transmission.h,
ModelInfo.h and other headers, and make it hold still.

- Reproduced with one `uint8 GetCurrentGear() const;` in `CVehicle`: 109 bytes, every difference a stack offset. The `/FAs`
  frame showed `_this$`, `tv987`/`tv985` and `curTime`/`targetAngVel` packed differently; every `$<id>` suffix one higher.
- A sweep of 0-75 declarations in Vehicle.h matched at 0 and 22-64 and broke at 1-21 and 65-75: period 64.
- Declarations inside the function, or right before it, never changed anything; a binary search over top-level positions
  in Camera.cpp found the boundary at `extern CHandShaker gHandShaker[6];`. Pads ahead of the very first include showed the
  threshold is absolute: the function matches while gHandShaker's symbol number mod 64 is 21-63.
- Moved the class and the `extern` to Android's place for `gHandShaker` (ahead of `gPlayerPedVisible`) and dropped #1910's
  32-declaration pad: 51b120 and 518500 match, with 8 and 10 declarations of room before the copies. Every Camera.cpp
  function compares as before (the same 20 drafts).
- Took the copies `4f4c00` (`cTransmission::GetGearMaxVel`) and `4f4cb0` (`CVehicle::GetCurrentGear`) with Android's
  getter calls in AEVehicleAudioEntity.cpp. They used 7 of that room, so 51b120 has 1 declaration of room left. The
  same pair flipped AllocateDefaultTasks (5f8180): PedGroup's pad re-tuned from 57 to 50 (only 50 of 48-62 worked).
  `4c2610` no longer minds `GetGearMaxVel`, so Transmission.h's old comment went.
- Not solved: no form of the function's body changes the threshold, so 51b120 will flip again when the headers ahead of
  Camera.cpp's `extern` gain 2 more symbols. Main's pad, with the copies, would have left 518500 with 1 too.
