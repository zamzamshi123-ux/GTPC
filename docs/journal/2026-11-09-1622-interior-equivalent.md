# 2026-11-09: Interior_c::GetTileStatus and FindBoundingBox as equivalent (#189)

**Done:** `Interior_c::GetTileStatus` (5918e0) and `FindBoundingBox` (5922c0) are recorded with `--equivalent`. Each
differs only in the base and index of the tile read (`[ecx + eax + 0x68]`), in functions the crack moved
(config/rewritten.csv). Source unchanged but for leaving `NONMATCHING`.

**Left:** the rest of #189, as before.
