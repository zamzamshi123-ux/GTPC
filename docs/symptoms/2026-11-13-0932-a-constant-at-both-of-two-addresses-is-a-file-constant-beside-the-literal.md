# "data at 0 of .rdata is at both A and B" for a float: one of the uses reads a constant of the file, not the literal

Folded into docs/decompiling.md#constants-and-data on 2026-11-14.

Family: data

**Symptom:** a draft's bytes are the original's and `try-func.py` still says `data at 0 of .rdata is at both 871d94 and
858624`, once per use of the literal. `CVehicle::AddSingleWheelParticles` (6de880): its `fSusRatio >= 1.0f` reads
871d94, its three other `1.0f` read 858624.

**Try:** look at what's round the odd address in `asm/rdata`. 858624 is the shared `__real@3f800000`; 871d94 sits in
Vehicle.cpp's own constants, between `HEADER_CONST_50` (871d90, handlingMgr.h) and `PLANE_STALL_ANGLE` (871d98), which
cl reads from memory as `static const float`s. So the original compared with a named constant whose value is 1.0f.
Android folds it and has no name for it: a `static const float unk_871d94 = 1.0f;` ahead of the function, used in that
one comparison, gives the reference and the alias (`__local_src_Game_Vehicles_Vehicle__unk_871d94,unk_871d94`). The
message was there under the draft's 24 differing bytes all along, so read the lines above `bytes differ` too.
