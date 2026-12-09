# cl sinks callee-saved pushes past an early return that the RenderWare original saves on entry

Folded into docs/decompiling.md#callee-saved-saves on 2026-11-15.

Family: locals

**Symptom:** a RenderWare function is the original's byte for byte except its prologue: the original pushes `ebp` and
`esi` with `ebx` on entry, before the first `if (!call(...)) return 0;`, where cl pushes only `ebx` there and the other
two after the test, so the first return pops one register instead of three. Seen in `RpClumpStreamGetSize` (`74a5e0`,
#337), whose other 0x180 bytes are the same. The original isn't saving everything on entry as a rule: it pushes `edi`
after the second return there, as cl does, and in `GeometryListInitialize` it pushes `ebx` after the failed
allocation's return. Of the RenderWare rows in `config/matched/`, 58 drafts and 8 matching functions have a register
pushed on entry that the code before the first `ret` never uses (a scan of the prologues). In the 8 matching ones the
first return comes after a loop or inside a `switch` (`RtAnimAnimationCreate`'s inlined search loop,
`RwImageGammaCorrect`), where cl doesn't sink either; in the drafts it's a straight path from the entry.

**Try:** nothing found that keeps both. Nesting the rest of the function in `if (call(...)) { ... }` moves the pushes
to the entry, but cl then sends the two returns to one epilogue at the end, where the original gives each its own in
place (an `else` around the rest, a size of 0 returned once at the end and nesting the second test too did the same).
No flag changed it: `/G3` to `/G7`, `/GB`, `/Ox`, `/Og`, `/Os`, `/Ot`, `/Oy-`, `/Ob1`, `/Gs`, `/Ge`, and the `C2.DLL`
switches `/d2NoLUR`, `/d2nodlp`, `/d2noehopt`, `/d2loopopt`, `/d2datasort`, `/d2off0` to `/d2off32` and `/d2db1`,
`/d2db2` (`/d2dlp` crashes the compiler). The nesting is what `_rwPluginRegistryAddPlugin`'s comment (#376) found;
where the function has one failure path it's worth trying, as there's no second return to merge.
