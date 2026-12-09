# Process_DW_BirdyCam (51b850) follows its own statics' numbers

Family: tools

**Symptom:** a Camera.cpp change that keeps `TheText`, `"BUSTED"`, `gHCM` and `gHandShaker` in their windows still
breaks 51b850 (Process_DW_BirdyCam) alone. Its statics (`range1` and the rest) moved: they're numbered where its
body is, so everything defined ahead of it moves them, and the top-of-file shifts of count-windows.py can't tell
that from the four pins.

**Try:** read `?range1@?7??Process_DW_BirdyCam@CCam@@QAE_N_N@Z@4MA` with `il-dump.py` and keep it at 46-63 or 0-11 mod
64 (on 51ec34033; a 64-step sweep of pads just ahead of the function matched at 30 consecutive counts). Main has it at 8; dat10's Camera.cpp `.data` put it at 36, and Android's own places for
the constructed definitions after StoreMatrixForMirror (`gpCamColVars` and the four `DWCineyCamLast*` vectors, with
the DW cameras' data) and for `gHCM` (just ahead of Process_DW_HeliChaseCam) brought it to 63, in order, with
nothing else moved.
