# A hand-expanded SDK macro is smaller than the macro, and moves VC6's inline budget

Folded into docs/decompiling.md#vc6s-inliner on 2026-11-14.

Family: calls

**Symptom:** under VC6 a helper the original calls out of line at a function's last call site is expanded in ours, and
the log's last `caller` line has a little budget left over (`size=104 budget=120`). The helpers before it were written
from the asm as the statements the SDK macro expands to, without the macro's own block locals.

**Try:** write those helpers with the macro as Android has it, block locals included (Android's DWARF names them). In
batextur.c, Android's `rwstrncpyChecked` declares `const size_t n = (_size);` and, in an inner block,
`const size_t trunc = n - 1;`: with it `RwTextureSetName`/`RwTextureSetMaskName` are 127 in size where the hand-written
copy was 104, and `TextureDefaultNormalRead` 505 for 463, so `TextureDefaultRead` (7f40f0) has 32 left at the `""` mask
call and calls `RwTextureSetMaskName` as the original does (0x3f0 -> 0x3b6 bytes against 0x3d0, 103 -> 54 differing
instructions). The out-of-line copies compile the same either way, but the test has to stay `rwstrlen(_src) >= n`:
Android's `> trunc` gives `cmp eax, 1Fh; jbe` where the original has `cmp eax, 20h; jb`.
