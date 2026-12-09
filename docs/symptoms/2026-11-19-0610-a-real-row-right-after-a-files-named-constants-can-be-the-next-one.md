# A `__real` row right after a file's named constants can be the next named constant

Family: data

**Symptom:** a float literal has a config/data row of its own, under its `__real@` name, at the address just past the
file's named constants, and the function matches, so nothing looks wrong. Collision.cpp's constants section was
`858c00,src/Game/Collision/Collision.cpp,_MAX_HORIZ_MOUSE_ACCEL,16,00` (the headers' three at 858c00-858c08, then the
file's own 0.35f at 858c0c), and `ProcessDiscCollision`'s `< 0.77f` read the next row,
`858c10,src/Game/Collision/Collision.cpp,__real@3f451eb8,4,00`. No other unit's aliases give `__real@3f451eb8` another
address, so the second-copy test of [11-12-1329](2026-11-12-1329-a-second-copy-of-a-float-literal-is-a-named-constant.md) and
[11-13-0932](2026-11-13-0932-a-constant-at-both-of-two-addresses-is-a-file-constant-beside-the-literal.md) doesn't
show it.

**Try:** look the value up among libGTASA's DWARF const variables for the same file. Collision.cpp:2759-2760 declares
`DISK_MOVEMENT_HIT` (the 0.35, which we had as an invented `WHEEL_LIFT_LIMIT`) and `DISK_NORM_DOTPROD_LIM` in that
order, so the 0.77 is the file's fifth named constant, never a pooled literal (#3395). Declared together ahead of
`ProcessDiscCollision`, its first user:

```cpp
static const float DISK_MOVEMENT_HIT = 0.35f;
static const float DISK_NORM_DOTPROD_LIM = 0.77f;
...
if (CMaths::Abs(DotProduct(vecTempColNorm, disk.m_vecThickness)) < DISK_NORM_DOTPROD_LIM &&
```

the bytes stayed the same. config/data's row became `_MAX_HORIZ_MOUSE_ACCEL,20,00` and lost the `__real@3f451eb8` row;
its alias row went too, `unk_858c10` moved into the section (`unk_858c10,__placed_d858c00,16`) and the new alias is
`__local_src_Game_Collision_Collision__DISK_NORM_DOTPROD_LIM,unk_858c10`.
