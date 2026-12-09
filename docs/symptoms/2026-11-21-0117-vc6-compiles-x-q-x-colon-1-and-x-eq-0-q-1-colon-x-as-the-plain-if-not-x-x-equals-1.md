# VC6 compiles `x ? x : 1` and `(x == 0) ? 1 : x` as the plain `if (!x) x = 1;`

Family: flow

**Symptom:** a VC6 function clamps a value to at least 1 (a mip level's width or height) with plain ifs, gives other
code there, and a conditional expression looks like a way to get another shape.

**Try:** don't spend a build on it. rwx (#3639) measured `RwD3D9RasterStreamReadDDS`'s skip path (81f360,
d3d9dxttex.c, #3039) with the clamps as `x = x ? x : 1;`, as `x = (x == 0) ? 1 : x;` and mixed with the `if` form:
each one compiles like the plain ifs without the labels, the same 3200 bytes off. VC6 makes both
conditional expressions the same intermediate code as `if (!x) x = 1;`, so they can't stand in for the tagged labels
(`goto heightDone;`/`heightZero:`) there, which stay class O debt.
