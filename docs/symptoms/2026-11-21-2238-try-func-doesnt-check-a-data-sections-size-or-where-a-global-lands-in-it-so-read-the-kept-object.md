# try-func doesn't check a data section's size or where a global lands in it, so read the kept object

Family: tools

**Symptom:** you define a global the asm only referred to, and whole-file `try-func.py` says `0 failed`. Then
`build.py` stops before the link:

```
?gnTop@@3HA's section in src/Game/Collision/Collision.cpp is 984 bytes, and config/data/ has 976 for it
```

try-func compares functions, and the data a function's relocations reach, by address. It doesn't compare a placed
`.bss` or `.data` section's size with its config/data row, or where each global sits in it. nmx (#3754) found this
with Collision.cpp's `gTopSphereCastTest`, which Camera.cpp reads. A plain `bool gTopSphereCastTest;` landed at
offset 0 of the file's `.bss`, or ahead of the static `gbTryDoubleSidedCollision`. The original has it at 9655e5,
after the static.

**Try:** run the full `build.py` after any change to a file's globals, as only its data check sees the section. To
see where each global landed before the link, keep try-func's object and read its symbol table:

```sh
try-func.py src/Game/Collision/Collision.cpp --keep DIR
llvm-objdump -t DIR/src_Game_Collision_Collision.obj | grep -E 'gTopSphere|gbTryDouble|gnTop'
```

With `= false`, `?gTopSphereCastTest@@3_NA` is at 0x55 of the section that starts with `?gnTop@@3HA`. That is
965590 + 0x55 = 9655e5, the original's place (Collision.cpp:56). Why the initialiser moves it is in
[11-20-1342](2026-11-20-1342-under-the-precompiled-header-zero-initialised-globals-follow-the-plain-ones-in-definition-order.md).
A section that grows at its front can be moved with `data-rows.py --grow`
([decompiling.md](../decompiling.md#moving-data-to-source)). Here the original's layout said the global goes after the
static, so the initialiser was the fix.
