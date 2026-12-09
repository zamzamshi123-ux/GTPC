# 2026-11-09: InteriorGroup_c::ContainsInteriorType as equivalent (#191)

**Done:** `InteriorGroup_c::ContainsInteriorType` (595250) is recorded with `--equivalent`. Only the padding before its
loop differs (six `nop`s for cl's 6-byte `lea ebx, [ebx]`), in a function the crack moved (config/rewritten.csv). Source
unchanged but for leaving `NONMATCHING`.

**Left:** the rest of #191, as before.
