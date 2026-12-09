# Score a unit's function-local statics against config/data's original addresses, as main's own can be out of order, and link7's .data bytes in place can fall while the order improves

Family: tools

**Symptom:** you're judging a definition order for a unit with many function-local statics, and need to know whether
its statics come out right. Two measures mislead:

- "The same order as main": main's own order may not be the original's. In Camera.cpp, main's statics were 69 out of
  the original's address order (48 in `.data`, 21 in `.bss`), so a search that kept main's order (ordf,
  [2353 (statics)](2026-11-24-2353-function-local-statics-follow-emission-order-so-moving-a-static-free-callee-later-can-move-its-callers-statics.md))
  ruled out better orders.
- `link7.py --compare`'s data-layout groups: they check public symbols only, so they don't see function-local
  statics at all. Its one `.data` and one `.bss` group out of place on main are LIBCMT's fpinit.obj (`__fltused`) and
  Heli.obj, not Camera's.

**Try:** score each candidate's statics against their addresses in config/data (Camera.csv for Camera.cpp), as ordc
did (#4112, #3750; `~/.cache/gtasa-pc/fm/ordc/kit/dordlib.py` and `lay.py`). Two numbers:

- **Order:** the statics less the longest run already in the original's address order, per section. It shows whether
  a candidate brings them closer.
- **Exact address:** simulate LINK's layout of the object's sections from the group's start, and count the statics at
  the original's address.

ordc landed Android's order refined by reorder.py's neighbour search, with every function kept on its side of each
count-fragile function (`--keep-sides`, so no count window moved). Camera.cpp went from 29 to 20 of 221 out of place
(215 to 206 of 11810 in all), and its statics from 69 to 53 out of order. Seven renumbered static guards were renamed in
config/data/Game/Core/Camera.csv, and the bytes are the same.

**The exact count can fall while the order improves.** In the new order `CCam::Process_FollowPed_SA` is held one pass
longer and comes out after `CCam::Process_FollowCar_SA`, so their 36 statics swap blocks and shift by 0x4c and -0x3c.
Main had them at their addresses only because earlier shifts cancelled out. So `.bss` went from 34 to 38 of 89 at the
original's address, but `.data` from 64 to 35 of 164. `link7.py --compare`'s `.data` bytes in place compares bytes at
fixed addresses, so it fell too, from 0x3f87e to 0x3f82a, while its first displaced byte moved on from 8ccc8c to
8ccca0. Read the order measure for progress, and the exact one for what's left: here, what keeps FollowPed_SA
waiting the extra pass. Moving FollowCar_SA's definition doesn't help, as it's held too and comes out in the same
place from five positions tried.

Of the other candidates, a free neighbour search reached 18 and 16 but broke 518500, and 51a740 and 51b850 (18 needs
three or more honest symbols ahead of 518500's keys, none found), and address order gave 33. None was better on the
statics.

**Found since (aud57, #4115, #3750).** What held FollowPed_SA was `CIdleCam::Process`, which Android's order put
above the `CIdleCam::Run` it calls
([11-25-0139 (callee below)](2026-11-25-0139-androids-order-can-define-a-function-above-a-same-file-callee-the-original-had-it-below-so-check-each-android-order-move-for-that-before-blaming-a-header-inline.md)).
Defined after Process_AimWeapon, with three more moves below the last count-fragile function, Camera.cpp went from 20
to 16 out of place, its statics from 53 to 38 out of order (22 in `.data`, 16 in `.bss`), and `.data` at the
original's address from 35 to 69 of 164, more than main's 64 before #4112. aud57's own measure (`statord.py`, a
section-table layout with alignment) gives ordc's numbers exactly. It ranks with all three:

- **functions out of place**, from `link7.py --compare`;
- **statics out of order**, the count less the longest run in address order: the progress measure, as it counts the
  statics that still have to move;
- **statics (and `.data` bytes) at the original's address**: the finish line, as LINK 7.0's end state (#3736) needs
  every static at its address, but a prefix measure, since one block out of place shifts what follows until the
  sizes line up again (#4112's swap cost 29 statics at their address and only 116 bytes in place).

Of aud57's candidates, only the one that landed was better on all three.
