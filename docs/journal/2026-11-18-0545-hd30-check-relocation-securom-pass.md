# 2026-11-18: check-relocation.py runs the SecuROM pass on the moved exe (hd30)

Since #3164 the 204 dual and equivalent functions SecuROM rewrote have no asm, so `check-relocation.py` linked them from
`src/` as cl's plain code, and their slots couldn't be the original's.

**Done:**
- `securom.apply()` takes `moves`, an original address to its address in the exe being rewritten (check-relocation's
  `Mapping`, through `__placed_f<address>` in both maps). It reads each function where it moved to, re-assembles it
  there (so its branches out go where the link put their targets, and its absolute operands are as the link moved
  them), moves the patched ranges of `config/rewritten.csv` along, and writes the slot there. The table, the
  `asm/securom/` pieces, the slot sizes and the failures stay by original address. `build.py`'s calls are unchanged.
- `check-relocation.py` calls it on `build/gta_sa_moved.exe` with the moved map, says how many it rewrote, and fails if
  any can't be.
- `build.link_nonmatching(..., as_matching=True)`: check-relocation compiles every file as the matching build does.
  With the dual and equivalent functions placed from `src/`, their files took `NONMATCHING` in the non-matching link,
  and Camera.h's draft-only members moved ControllerConfig.cpp's numbers: 52fe10 (`GetControllerSettingTextKeyBoard`,
  matching) swapped its two stack arguments, 3 bytes.

**check-relocation.py's result** (no other job running; build.py had run first):
- 7ee937a47 (before #3164): 5843 bytes unexplained, 1m22s. 1522 of them in SecuROM's functions (44d520, 409a90,
  44d480, 44d790, 4152c0, 4442d0) and the rest as below.
- main f08ecd7f5, before this: 18178 bytes unexplained, 1m29s.
- with this: 204 of 204 rewritten where they moved to, 4305 bytes unexplained, 1m18s. All 4305 were in 7ee937a47's
  5843, none is in a SecuROM function: 4210 in `.data` from 8a4000 (pointer tables), 80 at 88df60 in `.rdata` (`00`
  became `cc`, a padding), 15 in five operands in 585fac-588421. So it still exits 1, as it did before #3164; these
  were not looked into.

Gates: build.py `matches`, sha256 of build/gta_sa_original.exe 23343eaae1b8ec10..., `try-func.py --all` 0 failed,
`build.py --nonmatching --link-only` built.
