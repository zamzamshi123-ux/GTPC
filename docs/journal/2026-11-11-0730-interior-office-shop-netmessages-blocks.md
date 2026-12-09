# 2026-11-11: InteriorOffice, InteriorShop and NetMessages' header-constant blocks

**Done:** 18 of #383's initialisers match: `84f760`-`84f800` from InteriorOffice.cpp and `84f820`-`84f8c0` from
InteriorShop.cpp, which now include Camera.h and handlingMgr.h as InteriorKitchen.cpp does, and `84f8e0`-`84f980` from
NetMessages.cpp, which already got them through its headers.

**Learned:** in `.bss` a file's plain globals come before its header block and its function statics after it, in
sections of their own ([symptoms](../symptoms/2026-11-11-0730-plain-globals-come-before-a-files-header-block-in-bss.md)).
That puts `84e3e0` in PtrList.cpp and says the block recorded under Placeable.cpp (`84e220`-`84e2c0`) is Physical.cpp's.

**Decided:** the two blocks between InteriorManager.cpp's and EulerAng.cpp's `.rdata` are InteriorOffice.cpp's and
InteriorShop.cpp's: both files include what InteriorKitchen.cpp and InteriorLounge.cpp do (Interior.h,
FurnitureManager.h, General.h), and those have blocks, where EulerAng.cpp and the other maths files include only maths
headers and none of Maths, Matrix, Quaternion and Vector has one. The block before CBugstarNetwork's vtable (NetworkPC.cpp's,
#201) is NetMessages.cpp's: not NetworkPC.cpp's, as its plain `sm_network_up` follows it in `.bss`, and of the rest only
NetMessages.cpp includes the ped, task and vehicle headers that files with blocks include. PtrList.cpp's block waits for
#165, and Physical.cpp's isn't moved here.

**Next:** `84d9f0` and `84ea60` still have two candidates each.
