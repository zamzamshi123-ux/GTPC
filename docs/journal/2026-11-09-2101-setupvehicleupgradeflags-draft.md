# CAtomicModelInfo::SetupVehicleUpgradeFlags as a draft

**Done:** #89's `SetupVehicleUpgradeFlags` (`4c4570`), from Android's source, recorded as a draft, with its 21 strings'
aliases.

**Learned:** this build's prefix tables are locals, filled on the stack after the upgrade test, where Android's are
`static const`; their IDs are Android's (the upgrade positions and the car frame IDs). The crack rewrote only the first
6 bytes, the store of `this` to `[esp]` with a zero displacement.

**Decided:** a draft, as about 130 lines of the diff are register and scheduling choices: the original tests each
table's first prefix before its loop, keeps `this` only on the stack, reloads `pName` for each `strncmp` and shares the two
found blocks' `or` and epilogue. Const or non-const tables and one found block reached by `goto` made no difference.
`VehicleModelInfo.h` and `HierarchyIds.h` are included only under `NONMATCHING`, so the matched functions in the file keep
their declaration count.

**Next:** the loop shape that keeps the first-prefix tests; once the rest matches, `--equivalent`.
