# 2026-11-07: CCustomBuildingDNPipeline from source, with one draft

**Done.** 33 of `Game/Pipes/MBR/CustomBuildingDNPipeline.cpp`'s 34 open functions (#222) match. `DNInstance`, `sub_5d63e0`,
`CustomPipeRenderCB`, `CreateCustomObjPipe` and the env map accessors came almost unchanged from `CustomBuildingPipeline.cpp`.
`sub_5d6850`, the day and night blend, is a draft with 19 bytes of scheduling left in cl's unrolled loop.

**Learned.** PC blends the two colour tables into the prelit colours on the CPU, a share of the atomics each frame (`nvc`, by
the atomic's address over `sizeof(RpAtomic)`), where Android's shader does. PC's stream write takes the table's first four bytes
for a pointer, and its size callback counts both tables. `GetExtraColorPtr` returns the address after the two tables. See the
symptom file of this time.

**Decided.** `unk_c02c20` is named `m_bDeviceSupportsVS11`: nothing writes it, and it's right after `ObjPipeline` in `.bss`,
as Android defines them, and it chooses the reinstance callback. The offsets `m_bCameraChange` steps through are `& 0xF`, but
it keeps Android's name and type. The workarounds copied from the building pipeline moved to #800 with this file's new ones.
