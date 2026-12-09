# The Steam exe's case-blind file order names a lowercase code-less file

Folded into docs/decompiling.md#static-initialisers on 2026-11-15.

Family: data

**Symptom:** a header-constant block (Camera.h's `MIN_HORIZONTAL_ACCEL` and handlingMgr.h's five) in "Game/Static
initializers" belongs to a file with no code, and the original's order leaves two candidate names. 84f9a0-84fa40 sit
after NetworkPC.cpp's set in `.text$yc`, their constants (866e50) after NetworkPC.cpp's vtables and strings, their
stores (bb421c) after `CNetworkPC::sm_network_up`. The original's order is case-sensitive, so both lowercase
netload.cpp and network.cpp come after NetworkPC.cpp, and neither has code or data of its own.

**Try:** find the same block in `deps/steam/gta-sa.exe`. VC10 folds the initialisers away, but each object still keeps
its 0.005/3.6/50 constants (`0a d7 a3 3b 66 66 66 40 00 00 48 42`) in `.rdata`, and the Steam build links its files in
case-INSENSITIVE order (boat.cpp and train.cpp before Vehicle.cpp, clouds.cpp before CustomCarPlateMgr.cpp). A lowercase
file moves there, an uppercase one doesn't. The block, still with its GUID ahead of it, sits between NetMessages.cpp's
block and NetworkPC.cpp's vtables (8b1c18), where only network.cpp sorts (netload.cpp would come before
NetMessages.cpp), so it's network.cpp's, and it matched there. Read a unit's owner from PC data that only one unit's
code refers to and that occurs once in each exe (`build/si2/steamblocks.py` in the statinit2 worktree, with `pe.py` and
`steampe.py`).

The block between Ped.cpp's and PedAttractor.cpp's (850dd0-850e70) stays put in Steam (8b7030, right before
PedAttractor.cpp's at 8b703c), so its file sorts between those two names with case ignored and with it, which no
Android file name does. MapStats.cpp and ModelIndices.cpp (84e110) sort the same either way, so this doesn't separate
them.
