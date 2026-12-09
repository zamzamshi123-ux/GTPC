# 2026-11-11: Android's CStore members in Store.h, and ModelInfo's ten ForAllItemsUsed copies (fm8g)

**Done:** fm7f's #1348 patch on main after #1664: Store.h has Android's Init, GetItemsUsed, SetItemsUsed and
ForAllItemsUsed with m_nextItem private, and CModelInfo::Initialise and ShutDown call them as Android does. With the
members in the header, ModelInfo.obj emits the ten `CStore<...>::ForAllItemsUsed` copies, which match the unreferenced
placeholders at 4c6020-4c61d0 in ShutDown's order (element strides 0x20, 0x24, 0x24, 0x24, 0x28, 0x28, 0x24, 0x308,
0x44, 0x40).

**Pads:** the header change moves three pads' registers: ComputePotentialPedCollideResponse (#1157, 4 bytes at 4c27d4),
CStats::ConstructStatLine (Stats.cpp, #1259, 3 bytes at 55b00f) and PedGroup.cpp's AllocateDefaultTasks (#1602, 9 bytes
at 5f8467). The copies were accepted against a matching build with the new members visible only to ModelInfo.cpp (a
temporary guard, not committed), then the guard was taken out.
