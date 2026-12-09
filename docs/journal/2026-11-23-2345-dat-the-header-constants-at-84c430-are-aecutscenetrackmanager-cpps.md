# 2026-11-23: dat, the header constants worked out at 84c430 are AECutsceneTrackManager.cpp's, not AEStreamTransformer.cpp's (#3736)

**Done:** AECutsceneTrackManager.cpp includes Camera.h and handlingMgr.h, and AEStreamTransformer.cpp no longer does.
The six initialisers of their constants (84c430-84c4d0), their `.rdata` (MAX_HORIZ_MOUSE_ACCEL, 3.6 and 50.0 at
85f0b0), their `.CRT$XCU` entries (8a46a0) and `.bss` (b612c0) move to AECutsceneTrackManager.cpp's rows
(config/functions.csv, config/matched, config/data); its `.CRT$XCU` is one block of 0x1c bytes now, the header's six
entries and its own. No byte of the build changes, and AECutsceneTrackManager.cpp's functions keep their bytes.

**Evidence:** LINK lays out each section group object by object, and in every one of them the original has these
between AECollisionAudioEntity.cpp's and AECutsceneTrackManager.cpp's own: the initialisers ahead of
AECutsceneTrackManager.cpp's 84c4f0, the `.rdata` ahead of AEDataStream.cpp's vtable (AECutsceneTrackManager.cpp has
no `.rdata` of its own), the `.CRT$XCU` entries ahead of its 8a46b8 and the `.bss` ahead of AEDataStream.cpp's
(it has no `.bss`). AEStreamTransformer.cpp's code (4f1750) is between AEStreamThread.cpp's and
AEStreamingChannel.cpp's, so an object there can't have data between AECollisionAudioEntity.cpp's and
AEDataStream.cpp's. An object of a file of its own with no functions in between would do too, but nothing names
one, and AECutsceneTrackManager.cpp's data has room for it in every group. Android's AECutsceneTrackManager.cpp doesn't
include either header; PC's reads them some way Android's doesn't, which isn't known.

`link7.py --emulate-order --compare` (origin/main 838391c4e, with link7.py's initialiser-only objects ranked by their
data / after): the shift of -0xc of `.rdata` from 85f0b0 to 85f3f0 (AEDataStream.cpp's to AEStreamingChannel.cpp's)
is gone, and section_drift's `.rdata` goes from 30.06% to 30.26%, its first drift still asm/'s 85a32c.

**Gates:** all passed (build.py `matches`, original 23343eaae1b8ec10, patched equal, try-func --all 0 failed, --nonmatching --link-only built, check-relocation 0 unexplained, link7.py --nonmatching --check exit 0, gen-ide.py --check, check-build-tools.py 0 problems).
