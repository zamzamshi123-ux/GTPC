# 2026-11-10: CTaskGangHassleVehicle::ControlSubTask matches

**Done:** #259's `CTaskGangHassleVehicle::ControlSubTask` (`6637c0`, 2528 bytes), from Android's, in four compiles. The
classes it needed (`CTaskSimpleFight`, `CTaskSimpleShakeFist`, `CCollision::ProcessColModels`) have landed since zsrv
left it. TaskGangs.cpp gains `Collision.h` and `ColPoint.h` and the three car hassle anim IDs (296 to 298) next to the
file's other Android anim constants; nothing else in the file moved.

**Learned:** PC's only differences from Android's are written ones: `MakeAbortable(...)` tested for true without
`== true`, the hassling ped's move state `< PEDMOVE_RUN`, the `Say` switch and the push direction switch as `if` chains,
and the car push's anim time set after each lookup ([the symptom](../symptoms/2026-11-10-1938-a-value-set-with-each-fallback-stays-on-the-x87-stack.md)).
The function is in `config/rewritten.csv` as patched at `663e8d`, but the restored instruction there is cl's own
`mov ecx, [edi + 47Ch]`, so it matches byte for byte and accepts.

**Next:** the rest of TaskGangs.cpp's leftovers in zsrv's last comment (the drafts 65f780, 660940 and 6669d0, 65da70,
6672f0-6674a0).
