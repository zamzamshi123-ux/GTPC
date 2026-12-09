# build.py's offsets are file offsets: the Camera.h flip was ProcessArrestCamOne, not Process_1stPerson

Folded into docs/decompiling.md#count-fragile-functions on 2026-11-14.

Family: tools

**Symptom:** with Android's `CCamera::SetIgnoreFadingForMusic` added to Camera.h, `build.py` says "21 bytes differ, the
first at file offsets ['0x117f2a', ...]". Read as `0x400000 + offset`, that's 517f2a, inside `CCam::Process_1stPerson`
(517ea0), and [2026-11-14-0519](2026-11-14-0519-one-more-camera-h-declaration-flips-process-1stperson.md) took it for a
fourth count-fragile Camera.cpp function with no pad. But `try-func.py` says Process_1stPerson matches with the change.

**Seen:** `.text` starts at file offset 0x400 and VA 0x401000, so VA = file offset + 0x400c00. `cmp -l` of the build
with and without the declaration gives three runs, 21 bytes in all:
- 0x117f2a, 9 bytes, VA 518b2a: `CCam::ProcessArrestCamOne` (518500), the swap of `mov esi, [esp+1Ch]` and
  `mov eax, [b6ec58]` at its loop's latch ([2026-11-12-1920](2026-11-12-1920-process-arrest-cam-one-follows-two-symbols-buckets-and-the-windows-arent-crossings.md)).
- 0x15a40f, 3 bytes, VA 55b00f: Stats.cpp's `CStats::ConstructStatLine` pad (#1259).
- 0x1f7867, 9 bytes, VA 5f8467: PedGroup.cpp's `CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTask` pad (#1602).

The inline adds 4 symbols ahead of everything in Camera.cpp: `il-dump.py` gives the "BUSTED" string 4 and `TheText` 7
(main: 0 and 3). With `TheText` at 7, sweeping the `ArrestPad` count from 0 to 63 (the string at 56-63 and 0-55) matches
at 8 pads only (the string at 0); main has 12. With 8 pads, a full build differs in Stats.cpp's and PedGroup.cpp's 12
bytes only. gHCM (17) and gHandShaker (63) stay inside their windows, so HeliChaseCam and CamManCam still match.

**Try:** map a build.py offset to a function with VA = offset + 0x400c00 (or `objdump -h` for another section) before
blaming one, and check it with `try-func.py`, which names the function that differs.
