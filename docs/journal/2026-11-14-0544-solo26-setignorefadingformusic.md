# 2026-11-14: solo26, CCamera::SetIgnoreFadingForMusic and what the Camera.h flip really was

Follows [solo24's symptom](../symptoms/2026-11-14-0519-one-more-camera-h-declaration-flips-process-1stperson.md), which
had Android's `SetIgnoreFadingForMusic` in Camera.h flipping `CCam::Process_1stPerson` (517ea0), a function with no pad.

**Found:** it doesn't. build.py's "first at file offset 0x117f2a" is VA 518b2a, as `.text` is at file offset 0x400 and
VA 0x401000. The 21 bytes are three pads: `ProcessArrestCamOne` (9 bytes, its latch swap), Stats.cpp's
`ConstructStatLine` (3) and PedGroup.cpp's padded `AllocateDefaultTask` (9). Process_1stPerson compares clean under
`try-func.py` with the change ([symptom](../symptoms/2026-11-14-0544-build-py-offsets-are-file-offsets-the-camera-h-flip-was-arrestcamone.md)).
So no fourth count-fragile function, and nothing to search for a natural placement of.

**Done:** `SetIgnoreFadingForMusic` is in Camera.h next to `ProcessMusicFade`, with Android's body, and
`COMMAND_SET_MUSIC_DOES_FADE` (script6.cpp) calls it as Android's does, with `ProcessCommands1000To1099` still matching;
script6.obj's copy at 4893b0 is accepted.

**Pads flip:** the inline puts 4 more symbols ahead of Camera.cpp's own: the "BUSTED" string goes from 0 to 4 and
`TheText` from 3 to 7. Swept with 0-63 `ArrestPad` declarations, ProcessArrestCamOne matches only at 8 (the string back
at 0); with 8 the build differs only in the Stats.cpp and PedGroup.cpp pads. The pads are left for the maintainer, so
this tree's build doesn't match and `try-func.py --all` refuses to compare.

**Next:** the maintainer re-tunes the three pads; ArrestPad wants 8.
