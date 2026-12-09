# CPhysical::SetTurnSpeed is dual

`CPhysical::SetTurnSpeed(float, float, float)` (45afb0, labelled CPhysical__setSomething), which SecuROM moved, is
recorded dual from script4.cpp's copy, as `SetMoveSpeed` (441130) was from gamelogic.cpp's: no source change, as
Physical.h's inline already gave both sides. `dual.py --diff` printed `not dual` with every line the same; the plain run
says `dual`.

Found by listing the functions in config/rewritten.csv with a certain config/steam.csv pair, a name and asm still in
place: of the 13, the MD5 ones have no source, Events.cpp's are #36's, and script8.cpp's two task constructors are only
called from script9.cpp's drafts (ProcessCommands1600To1699 and 1700To1799), so the matching build doesn't emit them.
