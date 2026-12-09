# A RenderWare file's rcsid decides where its constant statics sit in .rdata

Family: data

**Symptom:** a RenderWare function's code matches, but try-func fails on its function-level constant tables:
`data at 875240 differs: 0000... against 0464...`. The compared bytes past the table's end are alignment padding in
our object (4 zero bytes before the next 8-aligned static) where the exe has the next item directly.

**Try:** give the file the SDK's RCS id ahead of everything else:
`static const char rcsid[] = "@@@@(#)$Id: //RenderWare/RW36Active/rwsdk/.../<file>.c#1 $";`. Use the exe's bytes,
since the prefix is `@@` or `@@@@` and the revision differs from file to file. The SDK objects have it as `_rcsid` at
.rdata+0, and it shifts every later static by its length, which puts them at the exe's alignment. In
d3d9vertexshader.c the 84-byte id puts elements at +54h, the pointer tables at +58h/+68h and texMat at +78h, as in
rpworld.lib's object and the exe (875250). A pointer table the exe keeps in .rdata (`maskelements`,
`replicateelements` in 75f0b0) also needs `const RwChar *const`. Otherwise VC6 puts it in .data. None of this
changes code.
