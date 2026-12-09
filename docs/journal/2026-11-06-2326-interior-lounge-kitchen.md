# 2026-11-06: FurnishLounge and FurnishKitchen from source

**Done:** `Interior_c::FurnishLounge`, `Lounge_AddTV`, `Lounge_AddHifi`, `Lounge_AddChairInfo`, `Lounge_AddSofaInfo`,
`FurnishKitchen` and `Kitchen_FurnishEdges` match (#192, #193). The four `Lounge_*` were `sub_` functions listed under
InteriorKitchen.cpp, and `Kitchen_FurnishEdges` was `sub_596930` under InteriorGroup.cpp.

**Learned:** `space` is twice Android's and compared with 28, the last argument of `Lounge_AddTV` and `Lounge_AddHifi` is a
literal 0, and `GetRandomTrueFalse` is `rand() < RAND_MAX / 2` here. `sinkPos` tests for -1 first.

**Next:** `Interior_stuff_ctor`, `Interior_stuff_dtor` and `0Iostream_init__QAE_XZ_0` stay in asm: `InteriorManager_c`'s
constructor and destructor call them, not anything in the lounge, so they go with #194.
