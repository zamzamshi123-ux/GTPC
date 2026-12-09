# VC6's .bss is its name buckets, then the initialised ones in definition order

Family: data

**Symptom:** a RenderWare file's `.bss` (VC6 SP5 + Processor Pack, `/O2 /G5 /Ob2`) comes out in another order than the
original's, and moving the definitions around changes nothing (dat3, 2026-11-19: one- and two-letter names follow
`4 * c1 + c2`, three-letter ones land about 992 below `16 * c1 + 4 * c2 + c3`). Globals the file only declares sit
between its statics in the original (baclump.c's `_rpAtomicFreeList`), and some statics come after all the others.

**Try:** it's C1's hash table, found by reading C1.DLL (12.00.8943) and checked on 1,100 test names of 1 to 31
characters, all in the predicted order:
- C1's name table hashes a name as `h = h * 4 + (h >> 4) + c` over its bytes as unsigned, from 0 (10609d24; the lexer
  does the same at 1061cc75), keeps `(h >> 16 ^ h) & 0xffff` with the name and takes `h & 0x7ff` as its own bucket. For
  names of up to 4 characters the fold changes nothing, which is why dat3's short names looked like plain sums.
- The file scope's table has 1,024 buckets, by that value `& 0x3ff`, with the one defined last at the head of its
  bucket. The name is the identifier for a C global or static, and the decorated name for a function's static
  (`?matrixFreeList@?1??_rwMatrixOpen@@9@9`).
- At the end of the file the walk is cl 13's: bucket by bucket from 0. The statics with no initialiser are written as
  it goes. Those with one (`= 0` and `= NULL` too, which stay in `.bss`) are written after it, in the order they're
  defined, whatever their buckets. A global with no initialiser is a common, in no section. A static that nothing
  reads isn't emitted unless it has an initialiser. An object of 64 bytes or more is 8-aligned.
- So a section that rises in bucket order and then doesn't is the file's plain statics, then the ones with an
  initialiser, in definition order. A global that sits among a file's statics in the original is defined in that
  file, with an initialiser.
- RenderWare's SDK libraries in deps/rw36 are reference only, but their objects show the same thing: rpworld.lib's
  `d3d9vertexshader.obj` has `VertexShaderCache`, `TextArray`, `D3D9NumConstantsEffect`, `NumShadersInCache`,
  `LastVertexShaderDesc`, `D3D9UseVersion` and `_rwD3D9VertexShaderMaxConstants` at the exe's offsets, the last three
  out of bucket order. Reading a member's `.bss` symbol table there tells which globals a file defines.

`tools/bss-order.py SOURCE` models it for RenderWare's files (`vc6_value`), and `--hash --vc6 TEXT` gives a name's
value. With it, 21 RenderWare files' sections were placed (dat5, 2026-11-19): baclump, baworobj, bamateri, batextur,
badevice, bamatrix, bamemory, batkreg, wrldpipe, rpanisot, effectPipesD3D9, skind3d9, D3D9lights, d3d9usage,
d3d92drend, d3d9device, d3d9rendst, d3d9vertexbuffer, d3d9vertexshader, d3d9vertexshaderutils and
nodeD3D9SubmitNoLight.
