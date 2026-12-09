# 2026-11-12: Units for Game/Unknown's 77 functions (unk)

**Done**
- Placed the 77 `Game/Unknown` functions at 401000–403d5f (chunk #1) by call graph, data references and strings:
  all of them are one third-party object, Aladdin's HASP dongle API, whose data is the `_TEXT_HA` section. Wrote
  docs/symptoms/2026-11-12-2053-units-for-game-unknown.md with the evidence per function and the 79 `functions.csv`
  row changes (77 to `Libraries/HASP`, and 403d60/403d90 to `Game/Buildings/Building.cpp`, where they're already matched).
- No code: no existing unit can compile them, so nothing was tried with `try-func.py`. `build.py` ends in `matches` and
  `try-func.py --all` reports 0 failed on this branch.

**Learned**
- `_TEXT_HA` (c9e000–caebff) belongs only to this object: no other asm file references any of its 261 labels. The
  readable strings are in `deps/game/gta_sa.exe`; the compact exe's copy of its first 0x800 bytes is scrambled.
- The game never calls the API (sub_403D07 has no caller), so the `.obj` was on the link line and comes first in `.text`.

**Decided**
- Proposed `Libraries/HASP` rather than a game unit, so the range leaves the progress count and gets no chunk issue, like
  the other libraries. The durable fix is a `RANGES` entry in `tools/gen-units.py`, left to the maintainer.

**Next:** with the 79 rows moved, chunk #1 is empty and can be closed by the maintainer.
