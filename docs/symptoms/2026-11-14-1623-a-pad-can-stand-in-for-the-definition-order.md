# A declaration pad can stand in for the original's definition order

Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.

Family: locals

**Symptom:** a count-fragile function whose window is set by string literals it uses (2026-11-12-1349) needs a pad, but its
file defines its functions in another order than Android's DWARF (`decl_line`s, which Android's `src/` follows). Literals,
locals and parameters are numbered where each body is, so every function moved from after the fragile one to ahead of it,
or the other way, moves its literals. Two pads went this way (solo74):
- `Init_overlay.cpp` defined, ahead of `cHandlingDataMgr::LoadHandlingData` (5bd830), `CAnimManager::Initialise`, which
  Android has much later, and defined after it `Initialise3D`, `GameInit`, `InitialiseCoreDataAfterRW`, `Init1`,
  `ReadPlayerCoordsFile`, `Init2` and `CTempColModels::Initialise`, which Android has ahead of it. In Android's order it
  matches with no pad, at shifts 0-19, 21 and 38-63 (19 up, 26 down); the 31-declaration pad (#1600) is gone.
- `Stats.cpp` defined `BuildStatLine`, which `ConstructStatLine` (55a780) inlines, and fourteen more ahead of it, where
  Android has `BuildStatLine` right after it. In Android's order it matches with no pad, at 37 of 64 counts (25 before),
  with 1 up and 2 down; the 17-declaration pad (#1259) is gone.

Every other function of both files matched at every count tried, as the build places code by its script, not by the
object's order.

**Try:** before sizing a pad, put the file's functions in Android's order (`awk` the column-0 signatures of both files and
compare), compile, and sweep with `/FI` (`try-func.py ... --flags '/FI<N declarations>'`). Keep any PC-only function
next to what calls or installs it.
