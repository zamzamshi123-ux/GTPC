# Header comment lines and an inline body's constant move count windows' edges

Superseded by docs/symptoms/2026-11-15-0251-parallel-try-func-runs-poison-the-compile-cache-and-source-lines-move-no-window.md, which retracts it (decompiling.md#count-fragile-functions notes the retraction).

Family: locals

**Retracted** (2026-11-15-0251-*): compiled fresh, the maps are the same with and without the comment lines and the
`& 0xF`. The edges here came from objects that parallel `try-func` runs had left in the compile cache.

**Symptom:** a header change that `il-dump.py --function` shows adding no symbol ahead of a count-fragile function (every
number it refers to the same) still moves that function's window under uniform `/FI` shifts. On 97f43e295, Vehicle.h's
`GetBodyDirtLevelUInt8` given `& 0xF` (no new symbol, Camera.cpp doesn't use it) left `ProcessArrestCamOne` (518500) and
`Process_DW_HeliChaseCam` (51a740) matching at shift 0 but moved an edge of each: 518500 stopped matching at shift 12,
51a740 started at 24. Two comment lines above the getter, with the old body, did the same, and the two together also
made 51a740 fail at shift 1 (it had matched at 0-2). With one comment line and `& 0xF` it matched at 0-2 again. Serial
`try-func --flags /FI...` runs, repeated with the same results.

**Try:** measure a header edit's room with shifts, not only `il-dump` numbers: shifts 1, 2, 62 and 63 against main's,
serially. Keep explanatory comments for a count-sensitive header in the .cpp that needs them (Vehicle.cpp's `Render` has
GetBodyDirtLevelUInt8's), and check comment-only header edits the same way.
