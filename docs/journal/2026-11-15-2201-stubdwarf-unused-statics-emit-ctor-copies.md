# 2026-11-15: two unreferenced stubs placed from libGTASA's DWARF (stubdwarf)

**Done:** 411e10 is `??0CLoopTimer@@QAE@XZ`: Collision.cpp's DWARF has the class CLoopTimer (line 51) and an unused
file static `loopTimer` (line 85), both missing from Android's text; defining them emits the constructor's copy and
nothing else. 574330 is `??0CMousePointerStateHelper@@QAE@XZ`, from Frontend.cpp's definition of
MousePointerStateHelper (Android's Frontend.cpp:46, ahead of FrontEndMenuManager, as the original's .bss has them). Its
body sits in Frontend.cpp behind a Pad.h declaration, tagged FAKEMATCH (#2103), because the in-class body Android has flips
Stats.cpp's FindCriminalRatingString (55a210, 3 bytes).

**Learned:** an unused static with an inline constructor emits the constructor's copy but no initialiser, though the
deleted initialiser still uses up two `_$E` numbers, so the file's guard names (`?$S..`) move by two and need alias rows
(symptom 2026-11-15-2201). Of the other 28 distinct stubs, only 5b2ab0 has a DWARF-backed identity, CColAccelItem's
implicit constructor (Android's startCache allocates CColAccelItem arrays and PC's doesn't), with no backed PC form. The
game CUs' DWARF has no other unused static of a class type, and the stub units' dead locals of class type are nearly all
CVector-like classes whose copies are already placed in earlier files. Per-stub notes are in the brief's nearmiss folder
(stub-dwarf.txt).
