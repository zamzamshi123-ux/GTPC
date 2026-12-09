# CPools::Save and Load inline cost PedGroup.cpp's key 4, and nothing backed pays the 55 it would need

Family: tools

**Symptom:** CPools::Save and Load (5d0880, 5d0890) are among GenericGameStorage_overlap.cpp's inline copies, just
before its C_PcSave::SetErrorCode copy (5d08a0). Their one caller in the exe is GenericGameStorage_overlap.cpp's
(5d14df, 5d18fa). Made in-class bodies in Pools.h (PC's body: `if (!SavePedPool()) return false; return
SaveObjectPool();`), they keep their bytes. But try-func then fails two of the ten fragile units that read Pools.h:
PedGroup.cpp's 5f8180 and Init_overlay.cpp's 5bd830. The other eight match.

**Measured** (`il-dump.py`; `count-windows.py --shifts -32:31` with the move in):
- the move costs 4 ahead of both keys: CTaskComplexSequence's constructor 47685 to 47689 (5 to 9 mod 64), and
  Init_overlay.cpp's `"DATA"` 58 to 62;
- after the move, 5f8180 matches only at -9..-4, and 5bd830 at -32..-1, +1 and +15..+31;
- `return SavePedPool() && SaveObjectPool();` costs 2, and a `?:` form, but neither gives PC's bytes (try-func: 2
  failed).

So the payment has to be 55 to 60 symbols, or -4 to -9, ahead of PedGroup.cpp's key. Every body form costs more than 0,
and PedGroup.cpp's window ends at its current number.

**What the backed pool has there:** PedGroup.cpp reads Pools.h early (26449). Its headers ahead of the key (47689) that have
additions and reach three fragile units or fewer are listed below. The ones read more widely, such as Camera.h and
Ped.h, also move Camera.cpp's four pins and most of the others:
- VisibilityPlugins.h: 4, which also reaches Init_overlay and carctrl;
- fxSystem.h: 2 in functions, the only header PedGroup.cpp alone reads;
- Radar.h: 42, which also reaches Init_overlay and streaming. Of those, 28 are mobile-signature overloads of
  DrawBlips, DrawCoordBlip and similar, so they aren't PC declarations;
- TaskBasic.h's DWARF members of CTaskComplexSequence: about 7.

That's at most about 55, mostly overloads PC can't have had. The removals (header-pool's `drop`) that reach the key are
layout members or placeholders, and CColSphere's constructor, which changes code. None is a real removal.

**Not landed** (#3751). The move would be about 108 of `link7.py --compare`'s COMDATs from another object. After it,
savegame_overlay.cpp's first own function would be 5d1b70, so link7.py would place GenericGameStorage_overlap.cpp ahead of
it, as the original has.

**Try:** price an inline move at the key of every fragile unit it reaches before writing the payment. A unit sitting at
the top of its window (PedGroup.cpp's key at 5 with a window of 0-5) can only take a payment of a whole period less the
cost. Look for a backed removal ahead of the key before looking for 55 symbols to add.
