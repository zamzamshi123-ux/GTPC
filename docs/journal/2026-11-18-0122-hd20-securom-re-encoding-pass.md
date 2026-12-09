# 2026-11-18: a SecuROM re-encoding pass, so the matching build links the rewritten functions from src/ (hd20)

The user asked for a build step that makes SecuROM's modifications to the functions directly, so the compact exe is built
from source too, while the patched exe keeps building as it does without it.

**Done:**
- `tools/securom.py`: sr1's rules from #2526 ([11-14-2207](../symptoms/2026-11-14-2207-securoms-re-encoding-is-a-deterministic-reassembly.md)),
  written again as a tool, on capstone and nothing else. `rewrite()` re-encodes a moved function's cl code as a whole
  (base and index swapped, zero displacements dropped but an `ebp` base's, `cmp r8, r8` as `38`, `test r, r` turned
  round, 16-bit immediates as `66 83`, the padding a short `jmp` skips as nops, branches laid out again short where they
  fit). In a patched one it re-encodes only the instructions `config/rewritten.csv`'s ranges touch.
- `config/securom.csv`, which `securom.py` writes: a row per dual and equivalent function, with `tail` (`compact` where
  the bytes after SecuROM's code are the cracked exe's), the funclets' fill, and why a function is refused. It has no
  byte of the game. To make it, `securom.py` links the matching build with every candidate from `src/`, rewrites them
  and compares their slots and funclets with the compact exe. It stops if a byte outside them differs.
- `build.py`: the matching build places the functions the table doesn't refuse as matching ones, links, and rewrites
  their slots in the linked exe. It reads the `compact` tails from `deps/compact/gta_sa_compact.exe` (checked), and
  without that file it links those functions from asm/ and still matches (checked with the file hidden: 110 from src/).
  The patched build is unchanged and still matches `config/gta_sa_patched.sha256`. The build also fails while the table
  is out of date with `config/matched/`. `try-func.py` runs `securom.py` after a dual recording or whenever the table is
  stale, and `ci-pr-files.py` takes the table from a pull request (validated by column, as the patch is).
- `report.py`: a function is complete when the matching build links it from `src/`: matching, or dual or equivalent and
  not refused. Dual used to count as complete because the patched build links it. `--summary` now prints the complete
  figures too. `verify-cache.py` follows the new link's compiles.

**Learned:**
- 175 of the 204 dual and equivalent functions come out as the compact exe's bytes: 168 of 195 dual and 7 of 9
  equivalent (after hd19's #3154 made 451b70 dual), 164 moved and all 11 patched. 110 fill their slot with nops after the code, and 65 need the cracked exe's
  bytes there. The 29 refused are all moved functions whose bytes differ where SecuROM had one of its inline sequences:
  27 dual and 2 equivalent (45cea0, 4600f0).
- The rules leave all 982 rewritten functions that already match byte for byte unchanged (685 patched, 297 moved). For
  that, a patched function's code is decoded only up to where capstone stops, its jump tables.
- One patched case the prototype didn't need: 451b70's `66 81 3e ff ff` becomes `66 83 3e ff` at the start of its range,
  with the nop after it. 5674e3's starts a byte into cl's instruction, at its range's start, with the nop before. So a
  shorter form starts where the range starts (the crack's `jmp`), or ends where cl's did when it doesn't fit from there.
- Build time: 2m09s for a default build with nothing to assemble, the same as before (2m09s on origin/main, same tree);
  the pass itself is a couple of seconds of Python.

**Decided:**
- The unpredictable part stays small and explicit. Functions with sequences are linked from asm/, as before; there's no
  data file of their bytes. The 65 tails come from the compact exe at build time, and the table only says which.
- Equivalent functions go through the pass too: their status isn't touched (hd19 is converting them to dual), and the
  table is keyed by address, so it stays valid when one becomes dual.

**Next:** for the 29 refused functions, the cracked exe's `.HOODLUM` copy shows where the sequences were (sr1's
"oracle" idea). Whether the maker's collapse of them follows a rule too is untested; until then they stay asm.
