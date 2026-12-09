# 2026-11-07: CLinkList<CPed *>::Clear in Main.cpp

**Done:** `sub_53e8d0` (#161) is `CLinkList<CPed *>::Clear`, emitted by Main.cpp's call on `ms_weaponPedsForPC`. Main.cpp's stand-in for the list is gone, in favour of `Templates/LinkList.h`.

**Next:** `sub_53E5C0`, `sub_53E5E0`, `sub_53E8A0` and `sub_53E910` stay in asm. They're `CLink::Insert`, `CLink::Remove`, `CLinkList::Remove` and `ResetWeaponPedsForPC`, and nothing in Main.cpp calls them out of line, so no copy comes out of it.
