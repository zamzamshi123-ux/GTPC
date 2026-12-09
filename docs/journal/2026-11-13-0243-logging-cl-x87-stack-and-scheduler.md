# 2026-11-13: logging compiler: the x87 stack and the scheduler (lgx87)

**Done:** reversed cl 13's `C2.DLL` back end far enough to log two more stages, in a section of their own (`.c2x87`,
added after `.reloc`, so the .text cave, nearly full, isn't shared). The back end's driver is `107bb222`; dumping each
block's instructions between its phases (by lending the listing printer `10814955` the log's `FILE*`, which only works
once frames are laid out, after `1075a093`) showed where things happen:

- Lowering (`1072d87e`) turns the IL into machine instructions; a commutative x87 operation's operand order is the IL's
  order there, already set by the optimiser (`107686ba`, `107355ee` reorder the IL operands of the multiply). Not logged.
- The register allocator (`1071c796`) calls the x87 stack's allocator, `107a4e49` (P2\color.c): ranges sorted like the
  integer ones but ties to the higher `order` (`107a4c62`), weight <= 0 left in memory (`107a425e`), the rest kept on the
  stack if `107a6041` agrees, else spilled and the whole thing restarted. Logged: `x87 colour/memory/node`.
- `10758484` folds `fld st(0); fstp m` into `fst m`, and other peepholes.
- `107612a8` -> `10760964` is the list scheduler: regions from `1075f2df` (up to 80 instructions), DAG `10750f38`,
  priorities `1075f8e0` (weights per CPU model from `10751f78`, model `dword_1086c4b8 - 3`, 3 by default), issue loop
  `1075f614` with `1075f7be` picking from the ready list `108957f8` (sorted by `+2Ch` descending, ties `+36h` ascending,
  `1075fe29`). Logged: `sched`, `sched region`, `sched node`, `sched cycle`.

Twelve units' objects (PedAttractor, fxEmitter, TaskPlayer, AEWeatherAudioEntity, AEVehicleAudioEntity, Camera,
Automobile, Ped, Weapon, World, Heli, Bike), compiled with logging on, were the stock compiler's but for timestamps.

**Learned:** see the symptom file of the same time. The node layout and the formula are in decompiling.md.

**Next:** what `107a6041` checks before keeping a value on the stack; where in `107686ba`/`107355ee` the IL operands of a
commutative operation get ordered (#2054's rule), which would make the operand-order question loggable too; the
scheduler's unit model (`dword_1089565c`, `1089567c`) behind cycles where a ready instruction isn't issued.
