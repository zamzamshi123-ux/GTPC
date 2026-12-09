# 2026-11-13: logging compiler: the operand order of commutative operations (lgil)

**Done:** found where cl 13's `C2.DLL` orders a commutative operation's operands and logged it, in a section of its own
(`.c2ord`, after lgx87's `.c2x87` and lgblk's `.c2blk`; `build_order`/`patch_order` in `tools/patch-c2.py`). How it was
found: a scratch hook (kept out of the repository) that dumped every tuple's operands at each call in the optimiser
and lowering drivers showed `gA * gB`'s operands turned round inside `10714bd5`, the per-tuple tree builder that
`107686ba` and `107355ee` both run. From there:

- `10714bd5` -> `10710f06` -> `1070e839` -> `1070e87f`: `1070f18b` flattens a chain of one associative operation into
  one tuple with a list of operands (a float `-` stays as it is; an integer one becomes `+` and a negation).
- `1070eea3` gives each operand a rank at its `+10h` (`1070e30b`: high word 0 for a constant, 1 for another leaf, register
  count * 256 + size for a tree, +7 to the count for a call; low word the hash `1070e346`) and, for opcodes 630 (add),
  632 (mul), 635-637 (and, or, xor), 647 and 648, sorts the list with `1071115b` (a merge sort, stable) and `10711241`,
  highest first. `1070e8a4` rebuilds binary tuples in that order. Its own checks of a pair's ranks (`1070f253`,
  `10710d3f`) don't turn compares round: they keep source order.
- `1070e346`'s hash, by the leaf's kind (byte `+8`): a variable's symbol number (`+1Ch`) * 32 (16 bits, xored with the
  number >> 11), a C2 temporary's * 64, a temporary set once by its definition's hash, an address the number's halves
  xored, a reference through a pointer `offset + opcode - 584 + 256 * hash(base)`, a tree the sum of its operands'
  hashes shifted by their place plus `opcode - 584`, all 16 bits.
- The numbers: `10767fdd` (per function, from `107680df`) makes four pools of 32 symbols, numbered by `10702052` from a
  counter: 0-31 for kinds 4 and 5 (parameters, locals, front-end temporaries; 0 is C2's own), 32-63 kind 7 (globals,
  statics), 64-95 kinds 0-3 and 6 (C2's temporaries, made with kind 3 by `10708bd4`), 96-127; further pools take the
  counter's next 32. `10701d20` takes the next free symbol, and freed ones go on a free list keeping their numbers.
- The float lowering `107a24e3` (from `1071a21f`, for type class `0x4000`): for the same opcodes, a first operand of
  kind 5 or 6 (through a pointer) with a second of kind 1-4 is taken out (`107129b9`) and put back last (`107076e3`), at
  `107e71bc`.

Logged: `commute` (the sort, hooked at `1070eea3`'s call of `1071115b`, `1070ef5b`) and `commute ... lower` (`107e71d5`).
Thirteen units' objects with every hook on were the stock compiler's but for timestamps (PedAttractor, fxEmitter,
TaskPlayer, TaskAttack, AEWeatherAudioEntity, AEVehicleAudioEntity, Camera, Automobile, Ped, Weapon, World, Heli, Bike).
420 random two-leaf products (globals, a global's member, locals, parameters, members through two pointers, a constant,
with random earlier references) and #2054's 144 pointer-pair functions (`t46.cpp`) loaded first what the log put
first, every time. IsApproachable, PlayerControlFighter, FightHitCar and `t18.cpp`'s parity are in the symptom of the
same time and decompiling.md.

**Learned:** see the symptom, and the corrections added to #2054's (2026-11-12-1732).

**Helpers:** `/home/owner/.cache/gtasa-pc/helpers/lgil/`: `lc.sh <src> <tag> [flags]` (a logging compile into
build/ord), `same.sh` + `coffcmp.py` (stock comparison), `rnd.py <seed> <n>` (random products, log against asm),
`dumper.py`/`mkdump.sh` (the scratch IL dumper, patched into build/logging-cl's copy until patch-c2.py next changes).

**Next:** how the integer lowering uses the order (`1071a03b`); what opcodes 610, 646-648 are; when C2 frees and reuses a
number (IsApproachable's `w.z` at `$21`), which would say what in the source moves it.
