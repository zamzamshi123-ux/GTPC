# A header-constant-only object is placed by its data, not by the unit its constants are filed under

Family: tools

**Symptom:** a unit's code sorts in its folder's ASCII place, but its `.rdata`, `.data`, `.bss` and `.text$yc` sit in
another place of the same folder, and only header constants are filed under it there. AEStreamTransformer.cpp (nam,
#3750, on 4791757bb): Initialise and TransformBuffer at 4f1750 are between AEStreamThread.cpp and
AEStreamingChannel.cpp, but Camera.h's `MAX_HORIZ_MOUSE_ACCEL` (85f0b0), its `$S2` guard (8a46a0), `MIN_HORIZONTAL_ACCEL`
(b612c0) and six initialisers (84c430) filed under it are between AECollisionAudioEntity.cpp's and
AECutsceneTrackManager.cpp's (or AEDataStream.cpp's, where AECutsceneTrackManager has none) in all four.

**Why:** LINK puts every object in the same order in every section, so one object can't be in two places. A header
constant (`static const float x = ...` worked out at startup) gives a copy, an initialiser set and a guard to every
object whose file includes the header, whether the file defines anything or not. So the original had an object whose
file sorted between `AECollisionAudioEntity` and `AECutsceneTrackManager` (an `AECo[m-z]...`, `AECr...` or
`AECu[a-t]...` name), included Camera.h's chain and had no code or data of its own; libGTASA has no unit, header or
string for it. The constants were filed under AEStreamTransformer.cpp (#383) for ld, which places by address.

**Try:** before filing a header constant set under a unit, check that the unit's code is next to it in the folder's
order; a set alone in a slot is a code-less object, and its slot says what its name sorts as. Find them by comparing
each unit's place in each data section with its place in `.text` within its folder.
