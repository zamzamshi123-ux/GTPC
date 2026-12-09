# VC6: a callee defined above its caller moves the caller's registers; the binary's function order is the source's

Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-14.

Family: locals

**Symptom:** a RenderWare draft under VC6 has the original's code shape, frame and inlining, but its allocation is
off from the first instruction: ours keeps a local whose address goes to a same-file function (`&image` to
`PalettizeMipmaps`) in a callee-saved register, reloading it once after the call, and takes another register for the
zero; the original keeps that local only in memory (reloaded from its slot before every use) and gives the zero the
register ours gave the local. Neither the VC6 allocator log's priorities nor any source form of the caller changes
it. `TextureDefaultRead` (7f40f0, batextur.c, with TextureDefaultNormalRead inlined): `_image` prio 40 -> esi, zero in
ebx, 446 bytes off.

**Try:** compare the order of the file's functions in the binary with the source. Here the original has
TextureDefaultRead (7f40f0) before PalettizeMipmaps (7f44c0), TextureImageReadAndSize, TextureDefaultMipmapRead,
TextureRasterDefaultBuildMipmaps and TextureDefaultFind, while our file (and Android's) defined those helpers first.
Moving PalettizeMipmaps' definition below TextureDefaultRead alone matched it (and broke the two helpers that call
PalettizeMipmaps and now sat above it); putting all six in the binary's order matched TextureDefaultRead and kept
every other function in the file matched. So VC6, like cl 13 (2026-11-13-0720), uses what it has already compiled of
a callee when it allocates the caller, and only the callee's position decides it. Any RW draft whose difference is
register-only and that passes a local's address to a same-file function defined above it is worth this check.
