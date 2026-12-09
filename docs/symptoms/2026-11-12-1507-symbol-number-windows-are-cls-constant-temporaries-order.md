# Symbol-number windows are the order cl lets its constant temporaries go

Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.

Family: locals

**Symptom:** a function keeps its registers or stack slots only while some symbol's number mod 64 is in a window
(2026-11-12-1240, 2026-11-12-1349, #693), and finding the symbol and the window took sweeps of 0-64 declarations.

**What it is:** C2.DLL (13.00.9466) gives each constant and each global's address or memory operand a function uses a
temporary before register allocation, in a 64-bucket table at `1086fc4c` (inserted at `1071d787`). A constant's key is its
value, a symbol's its front end number (the symbol's field at +28h), and the bucket is the key mod 64. At `10721e55` the
temporaries nothing uses are let go bucket by bucket, from 0 to 63, newest first within a bucket, and that order changes
what comes after. Rotating the hash in a copy of the DLL (`(key + K) & 63`) confirmed it: K = 1 left `Process_DW_CamManCam`
as it is, K = 2 gave the layout the 1240 note describes (`_this$` at -152), a listing the same as 2 more pads give but for its
source line numbers, and K = 30 changed it too.

The numbers themselves come from the front end, which writes them in its intermediate files (`_CL_<id>gl` for globals,
functions, literals and statics, `sy` for parameters and locals). A copy of `CL.EXE` whose `_unlink` import is `_getpid`
leaves those files in TEMP, and `/Bd` says where (the `-il` prefix). A record is a scope byte, the number (two bytes,
little-endian, below 8000h; four above, `(word0 & 7fffh) | word1 << 15`), a storage byte (25h a literal, 24h a function's
static, 26h a compiler-made function), the name and its type. They're the numbers a listing's local names end in.

Checked against both notes:
- `gHandShaker` is 93630, bucket 62. With N pads at line 1 of Camera.cpp, try-func gave: N = 0, 1 match (62, 63), N = 2
  and 22 differ (0, 20), N = 23, 24 match (21, 22): the 21-63 window exactly. The log shows why: the unused temporaries are
  the constants 7, 15 and 21 and gHandShaker, and it has to be let go after the 21.
- `"CompPotPedCollResp"` (`??_C@_0BD@GFBOCKKP@...`) is 53587, bucket 19, in `ComputePotentialPedCollideResponse` (4c2610).
  The note's 35 up and 19 down make the window 0-54; try-func matched at 35 pads (54) and differed at 36 (55). The log has
  the constant 1207 in bucket 55 and 1209 in 57: the literal has to go before 1207. It crosses eight other unused constants
  inside the window with no effect, so only some pairs matter.
- #693's `AudioEngine` (pinned first in its file, 275, bucket 19) shares the table with the constant 48 of the call, as that
  note guessed.

**Try:** `tools/il-dump.py SOURCE --function DECORATED` for the numbers of what a function refers to, and the logging
compiler's `constant` lines for the order, from a count that matches and one that doesn't: the pair that swaps is the one
to keep apart, and the room left is the distance in buckets from the symbol to that neighbour.

**Not found:** the register allocator proper (P2\color.c). Its asserts are in cold code split from the hot paths, with no
file names in the hot code. What was found: register numbers are 1 eax, 2 ecx, 3 edx, 4 ebx, 5 esp, 6 ebp, 7 esi, 8 edi
(names at `1085e920`); a register is held as a register symbol whose +1Ch is that number (the listing's `; _this$ = ecx`
line reads it at `107ceaaf`); and `1075ac09` picks a scratch register round robin from `1086c2c4`, eax, ecx, edx, esi, edi,
ebx, ebp, starting after the last one it gave (`10865c34`). Nothing yet logs which candidate gets which register, or their
weights.

**VC6:** the same copy of its `CL.EXE` keeps C1.DLL's files, with the same record layout, so `il-dump.py` works for
RenderWare too. VC6's C2.DLL wasn't looked into (and 2026-11-12-0911 found its registers and slots don't follow the count).
