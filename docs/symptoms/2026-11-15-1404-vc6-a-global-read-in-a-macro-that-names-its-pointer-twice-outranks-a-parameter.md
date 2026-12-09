# VC6: a global read inside a macro that names its pointer twice outranks a parameter

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** under VC6, a global the function reads and writes many times (here `CurrentDynamicVertexBufferManager`) is
held in a callee-saved register in the original from the entry (`mov ebp, [global]`, write-through stores
`mov [global], ebp`), while yours keeps a parameter in that register (`mov ebp, [esp+0ch]`) and splits the global into
pieces that reload it from memory. In the logging compiler's first colouring pass the global's web has the lower
priority (47 against the parameter's 57 in `RwD3D9DynamicVertexBufferLock`). It fails, every web gets recoloured, and
the blocks downstream also change: an inlined callee's argument isn't hoisted from its loop, and the zero gets no
register.

**Try:** look for a local that copies a value worked out from the global (`vertexBuffer = Manager[Current];`) and is
then passed to a COM macro. `IDirect3DVertexBuffer9_Lock(p, ...)` expands to `(p)->lpVtbl->Lock(p, ...)` and names its
pointer twice. Passing the expression itself (`IDirect3DVertexBuffer9_Lock(Manager[Current], ...)` in each arm) adds the
global's references in the arms' blocks, and VC6's priority (refs x ranges x loop weight per block) puts the global's web
ahead. The VC6 CSE still loads the pointer once, so the code is the same, but the registers are the original's.
`RwD3D9DynamicVertexBufferLock` (7f5b10) went from 90 lines off its SDK object to 0 (#341).
