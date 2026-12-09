# 2026-11-09: CTheScripts::IsEntityWithinSearchLight as equivalent (#70)

**Done:** `IsEntityWithinSearchLight` (493900) is recorded with `--equivalent`, in a function the crack moved
(config/rewritten.csv). Its draft comment also named a scheduling difference (y stored before z loaded), but the
comparison goes instruction by instruction in order and finds only the `[esp]` encoding, so the comment is rewritten.
Source otherwise unchanged but for leaving `NONMATCHING`.

**Left:** the three `ProcessCommands`/`ControlSubTask` drafts, the earlier drafts, the `operator=`s and CSetPiece's copies,
as before.
