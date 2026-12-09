# A walk from a global reads through its register when a named copy guards it and the arm stores the variable again

Family: locals

**Symptom:** a pointer walk started from a global, `p = G; while (p->parent != p) p = p->parent;`, which an inlined
helper used to give: the original reads the first parent through the global's register before the copy
(`mov ebx, G; mov ecx, [ebx]; cmp ecx, ebx; mov ebp, ebx; je`), keeps it for the loop's first step
(`L: mov ebp, ecx; mov ecx, [ebp]; cmp ecx, ebp; jne L`), and the global's range and the variable's are coloured
early enough that registers elsewhere in the function are the original's. Written out with the global (`p = G`, a
guard on `G->parent`, a `parent` local), the guard reads through the variable after the copy, or the loop gets a
pre-header load of its own (`mov ecx, [ebp]`), or the colour priorities move (docs/symptoms/2026-11-24-1032).

**Try:** a named copy of the global for the guard, and the variable stored from it again inside the guard's arm:

```c
targetRaster = G;
p = G;
if (targetRaster->parent != targetRaster)
{
    p = targetRaster;
    while (p->parent != p)
    {
        p = p->parent;
    }
}
```

- The guard is on the copy, so it reads through the global's register (the copy is coalesced with it). `p = targetRaster`
  in the arm is a copy of a local, which is propagated into the loop's first `p->parent`, so that is the guard's
  expression and the loop needs no load before it.
- `p = G` ahead of the guard gives the variable its value on the other path. Being a load of the global, not a copy of
  the local, it doesn't make `p` the name the guard is read through. `p = targetRaster` there does (578 bytes in
  rwD3D9RasterCopyQuad).
- The store in the arm is in the guard's block, which refers to more ranges than an `else` arm. That gives the variable
  priority 36, weight 30, the inlined parameter's own. Without that store (574), with it in an `else` arm (497), or
  with the global in place of the copy (498), the variable is coloured after the srcRect temporaries.

Seen in rwD3D9RasterCopyQuad (4caae0, d3d9raster.c, cl 13): a `do` or `for` loop in the arm and a guard on
`targetRaster->parent != G` all match too, and the colour log is the helper's, node for node. Nothing backs the guard
or the repeated store, so they're tagged (#2892).
