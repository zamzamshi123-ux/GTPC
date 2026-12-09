# An include move can reorder the copies LINK discards, in objects that don't keep them, so the image shows nothing and only a per-object compare sees it

Family: tools

**Symptom:** a header include move changes one object's kept copies, and the map, `link7.py --compare`, seq3 and
every gate say nothing else moved. But the raw objects of many other readers changed too. LINK takes each inline
copy from one object, so the same copy in every other object is thrown away, and an order change among the copies
an object throws away never reaches the image or the map. Two audits this round compared every raw cl object of the
two trees:

- **#4303** (Events.h's Vehicle.h and Wanted.h; aud122, #3750
  [7233199440](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7233199440)). Of 476 objects,
  414 are identical and 62 differ:
  - 43 only in the symbol table and debug bytes;
  - 19 in `.text` COMDAT order. Every COMDAT's bytes and relocations are the same.

  No `.bss`, `.CRT$XCU`, `.data`, `.rdata`, `.text$yc`/`$yd` or `.xdata$x` section differs anywhere. Of the 19, only
  carai's kept copies change order. In the other 18, among them carctrl, Events, PlayerPed, PedGroup, TaskAttack,
  TaskCar, Weapon and the script units, only copies LINK discards move. Each object's order of kept copies alone is
  the same.
- **#4306** (Events.h's tail; aud123, #3750
  [7234376011](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7234376011)). 418 objects are
  identical and 58 differ, and 35 of those are the same once cl's `$L`/`$S`/`$T` numbers are normalised.
  - `.bss`, `.CRT$XCU` and `.data` are the same in every object.
  - `.rdata` differs only in EventHandler.obj, in the order of duplicates it discards: CTaskSimpleSay's and
    CTaskSimpleCower's vtables, kept from script8, and `__real@38000000`/`__real@38000100`, kept from streaming and
    carai (evh3).
  - 23 objects differ only in `.text` order, and kept-copy order changes only in Events, EventHandler and script8.
    Discarded copies move in PedGroup.obj (7), Automobile.obj (CPools::GetPedPool and GetObjectPool) and script5.obj
    (CPedGroup::GetGroupMembership), the readers whose include lines #4306 added.

**Try:** count it as latent, and say so in the PR. Nothing in today's image depends on it. It would show if one of
those objects became the object a copy is kept from: a header body moved to its `.cpp`
([doc67's hdm file](2026-11-28-0151-a-header-body-moved-to-its-cpp-takes-its-symbols-from-every-reader-so-each-move-frees-count-room-and-shifts-it-between-units.md)),
or an earlier object in LINK's order losing the copy. Its discarded order would then be the one LINK writes. Neither
has happened yet, so this is aud122's reading, not a seen breakage.

To see it:

- **objcmp.py** (zsrv's scratch `fm/aud122/kit/objcmp.py A_SRC B_SRC [TOOLS]`) compares every raw `.obj` of two
  `build/src` trees (not the `.ready` ones), with relocations resolved to symbol names:
  - the sections other than `.text` in section order, with each `.bss` and `.data` symbol's name, index and value;
  - `.text` COMDATs by their defining symbol, so order doesn't matter, with any order change reported on its own.
- **moved.py** (`fm/aud122/kit/moved.py A_SRC B_SRC MAP OBJ...`) sorts an object's order change into copies the map
  keeps from that object and copies it discards.
- **txnorm.py** (`fm/aud123/kit/txnorm.py`) and evh3's `txcmp.py` normalise cl's numbered labels and statics first,
  as the numbers shift with any change above them and hide nothing.

Keep a copy of the base tree's objects (`fm/evh3/objs-main`, `fm/aud123/objs-main`), because the next build
overwrites them. And read a "kept-copy order changes only in X" line as the claim the map can check. The rest is
what only objcmp can see.
