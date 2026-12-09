# VC6 keeps a bracketed negation sign-first; without the brackets it negates the product or folds the sign, and a split is forwarded back

Family: floats

**Symptom:** a RenderWare (VC6) function has `(-a) * b` with the brackets tagged, and every way of writing it without
them gives other x87 code. `_rxD3D9VertexShaderDefaultLightingCallBack` (761170, d3d9vertexshader.c, #2975):

```c
shaderConstantPtr->y = (-cosAngle) * (1.0f / 0.001f);
...
shaderConstantPtr->y = (-cosAngle) * invRange;
```

**Try:** nothing plain has been found; know what VC6 does with the alternatives before trying more. rwx (#3639)
measured them on main c88342874 with build.py's RenderWare flags against the exe's bytes. VC6 keeps the bracket in the
tree, so only `(-cosAngle) * k` or `k * (-cosAngle)` gives the object's code. Without the bracket it rewrites
`-a * b` as `-(a * b)` (`fchs` after the `fmul`, one `fxch` fewer) in the invRange arm, and in the constant arm folds
the sign into `1.0f / 0.001f` (no `fchs` at all). A local `minusCosAngle` spills (16 bytes more), and the split
`y = -cosAngle; y *= k;` is forwarded back into the unbracketed tree. `-(cosAngle) * k`, `k * -cosAngle`,
`-(cosAngle * k)`, `-cosAngle / 0.001f`, `-cosAngle * 1000.0f` and `-cosAngle * shaderConstantPtr->x` all differ.
The brackets stay tagged as class O debt. cl 13's side of the same question is crL's
([11-21-0004](2026-11-21-0004-the-tagged-bracket-issues-measured-each-bracket-is-a-paren-count-and-none-has-a-backed-stand-in-yet.md)).
