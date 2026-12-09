# Under VC6, an inline helper whose only job is a local's scope gives the same bytes as a bare block with that local

Family: calls

**Symptom:** a RenderWare draft matches only through a `static __inline` helper that no SDK header or object backs, and
the helper does nothing a macro or the caller couldn't: it takes a pointer, copies it into a local, and steps that
local. `_rpD3D9SkinVertexShaderMatrixUpdate`'s `sub_7c78a0_inline` (skind3d9.c:90-107 (at e0e176ca8), FAKEMATCH #2547)
writes a transposed bone matrix through its own `RwReal *constant`. It's called three times (skind3d9.c:145, 158, 170
(at e0e176ca8)). The helper's pointer is what gives VC6 the original's +28h bias and its ascending stores (the notes at
skind3d9.c:70-86 (at e0e176ca8)).

**Try:** write the helper's body at each call site inside a bare block that declares the local, before taking the
helper's inlining as the lever:

```c
{
    RwReal *constant = (RwReal *)&shaderConstantPtr[i * 3];

    *constant++ = result.right.x;
    ...
    *constant = result.pos.z;
}
```

rwt (#3783) found this gives the same bytes: whole-file try-func, 0 failed. So what the helper buys is the local's
scope, not the inlining. The same local at the loop's scope is 14 bytes off, and at the function's scope it differs
too. A macro with its own
`MACRO_START`/`MACRO_STOP` block and local would give the same block. The block isn't backed either, so swapping the
helper for it would trade one tag for another, and rwt left the helper as it was. The finding narrows what #2547's
lever is. A backed form needs a block-scoped pointer from the SDK's text, or from Android's RWMBR text for the same
helper. Under cl 13, moving a scalar or pointer local to another scope was free in 90 functions
([11-20-1050](2026-11-20-1050-a-loop-variable-in-a-block-declared-before-the-header-was-declared-in-the-enclosing-block-and-scalar-scope-moves-are-free.md)).
Here, under VC6, the pointer's scope changed the bytes.
