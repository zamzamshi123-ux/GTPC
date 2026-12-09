# An enum added to a shared header moved another file's locals

Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.

Family: locals

**Symptom:** after adding Android's three-value `GROUP_COMMAND_*` enum to `CEventPlayerCommandToGroup` in Events.h, the
full build stopped matching in `CTrain::AddNearbyPedAsRandomPassenger` (6f8170, train.cpp, which includes Events.h but
doesn't use the class): `mov [esp+0x2c], ebx` where the original has `[esp+0x34]`, four bytes in all, two locals'
stack slots swapped. Thirteen new `TASK_GROUP_*` values in TaskTypes.h did the same in combination with it, and either
header change alone was fine. `try-func` on the train function compared against the last (failing) build and said
`matches`; copying `deps/compact/gta_sa_compact.exe` over `build/gta_sa.exe` showed the difference.

**Try:** keep the shared-header change small and bisect it by reverting one header at a time against the original exe.
#56 kept the TaskTypes.h values and wrote the two command types as commented literals in PedGroup.cpp instead of
touching Events.h. Like the `4c27d4` family in the brief: any header change can move another unit's frame, so run the
full `build.py` after one, and find the function from the differing file offset with the PE section table (file offset
plus 0x400000 is not the address here: .text's raw offset differs from its RVA).
