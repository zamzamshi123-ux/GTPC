# A header constant followed by padding fails its initialiser's data check

Folded into docs/decompiling.md#constants-and-data on 2026-11-15.

Family: data

**Symptom:** a header-constant block's initialiser compiles to the asm's bytes, but `try-func` refuses it with `data at
<constant's address> differs: 0ad7a33b00000000 against 0ad7a33b66666640` (or `6666664000000000 against 6666664000004842`
for `3.6f`), while the file's other initialisers accept. Seen in Frontend_PC.cpp (`84ee60`, then `84eea0`): its `.rdata`
section had the three constants at 0, 4 and 8, then `ControllerActionsAvailableOnFoot`, which is 8-aligned, at `0x10`. The
data check compares from a symbol to the next one, padding included, so the last constant took 4 bytes of zeros where the
original has the next constant. Putting Camera.h before AudioEngine.h (which brings handlingMgr.h) only moved the padding
from `MAX_HORIZ_MOUSE_ACCEL` to `HEADER_CONST_3_6`. In the original, the file's unnamed settings-version `const int32` (6,
`unk_865588`) comes right before `0.005f`, so the array starts at `0x10` with nothing in between.

**Try:** compare `llvm-objdump -t build/src/<unit>.obj` for the section holding the constants with the asm's `.rdata` around
the block, and look for an item that comes before or after them in the original and is still `extern` in the source. Defining
Frontend_PC.cpp's `unk_865588` (it was `extern "C"`) before `#include "../Core/Camera.h"` put it at offset 0 and the
constants at 4, 8 and `0xc`. Then all six initialisers accepted and every matched function in the file still matched. Its
alias row became `__local_src_Game_FrontEnd_Frontend_PC__unk_865588`. AEVehicleAudioEntity.cpp's `84cd70` (left out of
#1179 for the same message) is probably the same case.
