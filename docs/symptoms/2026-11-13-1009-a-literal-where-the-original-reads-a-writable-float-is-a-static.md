# A literal where the original reads a writable float: a `static float`, in the function or the file

Folded into docs/decompiling.md#constants-and-data on 2026-11-14.

Family: data

**Symptom:** `try-func.py` prints `data at 0 of .rdata goes to 8d5e48, in a section that's the other kind` above the
byte count, for a draft whose code is otherwise in place: the draft multiplies by a literal (`__real@3dcccccd`, 0.1f)
and the original's `fmul` reads a float in `.data` that holds the same bytes. `CBrightLights::Render` (7241c0): Android's
`float Size = 0.1f;` in the small traffic light's case, read twice from 8d5e48.

**Try:** look at what's round the address in `asm/data` and in the file's aliases. 8d5e48 comes right after 8d5e44,
which is already `C3dMarker::Render`'s function static (`static UInt8 unk_8d5e44 = 255;`), and nothing else reads it,
so it's `static float Size = 0.1f;` where Android has the local: cl reads a static that's never written from memory,
as it isn't `const`. `--accept` then writes the alias itself
(`__local_src_Game_Renderer_specialfx_?Size@?BH@??Render@CBrightLights@@SAXXZ@4MA,unk_8d5e48`). Seen the same way and
not ours to edit: `CHeli::ProcessControl` (6c7050)'s `GetRandomNumberInRange(0.0f, 1.0f) < 0.15f` compares with a
writable 0.15f at 8d33a4.
