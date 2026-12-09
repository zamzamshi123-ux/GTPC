# 2026-12-02: streaming's math.h copies ahead of EmptyStreamingFunction0, through a tagged IL-only Placeable.h line (#4475, #4825)

**Done:** streaming.cpp reads `../Core/Placeable.h` right ahead of EmptyStreamingFunction0. This is sh2's Form 1
(#4475, 7330974105). It lands as FAKEMATCH #4825 (cleanup + ai, sub-issue of #4475), under the maintainer's standing
approval (2026-11-29) for tagged forms that place copies, and the 14:21Z rule for IL-only lines.
- math.h's fabsf, floorf and sqrtf copies (406c90-406cc0) now come ahead of the stub (406cd0), as the original's.
- Copies out of order (seq2) go 7 -> 4 (streaming 4 -> 1). Own stays 0, and LINK 7's `.text` diff goes 0xce -> 0xa5.
- Every function keeps its bytes. `.bss`/`.rdata`/`.data` groups are all in place.

**Why invented.** sh2 found nothing backed that adds the ~6-8 KB of unit IL the stub's key needs ahead of it:
- non-header text adds no IL;
- libGTASA's streaming.cpp has nothing with a body ahead of its first function;
- no CRT header choice helps;
- the `.bss` can't tell.

Placeable.h has no copy in the run and doesn't reach Camera.h (rule E1: the unit parsed Camera.h itself). Camera.h
reads Placeable.h a few lines later anyway. zsrv's user chose not to land this from zsrv's side (7331756865). This is
the maintainer's agent landing it under the maintainer's approval.

**Left:** CBoundingBox::GetBoundRadius (406d40). It needs another 1.86-2.2 KB of IL between the stub and ColModel.h,
within SetModelName's (1,728 B) and GetNumUsersOfStreamedScript's (293 B) slack. sh2's Form 2 places it with six moved
lines and two `.pch` moves, which is a fit rather than evidence. It isn't taken here.

**Gates** (main 7f8949b15 + this):
- build.py `matches`; both exes start 23343eaae1b8ec10, and the normal exe equals config/gta_sa_normal.sha256.
- try-func --all: 0 failed.
- `count-windows --shifts -2:2 --check`: passes (4087e0 unchanged).
- gen-ide --check: 0. --nonmatching --link-only: built. check-relocation: 0 bytes with no pointer.
- link7 --nonmatching --check: exit 0.
