# 2026-11-20: dat8, CustomCarEnvMapPipeline.cpp's two texture matrices as CustomPipeRenderCB's statics (#2746)

**Done:** the 0x80 bytes of `.bss` at c02d38-c02db8 (`matrix2` and `matrix`, two `RwReal[4][4]`) are placed, and
their asm/bss file is gone.

**How:** they come after CustomCarEnvMapPipeline.cpp's own section (c02d18-c02d38), which is where a file's function
statics go
([2026-11-20-1342](../symptoms/2026-11-20-1342-under-the-precompiled-header-zero-initialised-globals-follow-the-plain-ones-in-definition-order.md),
"Not this"). Only CustomPipeRenderCB uses them, one in each environment map stage's block. As a `static` at the top of
each block, cl gives each its own section, `matrix2` (bEnvMap2's) first, as the original has them. Both are
64 bytes, so 8-aligned. Their config/aliases rows take the `__local_` names of the statics. Android's file has neither:
they're PC's, and the asm's names are kept.

**Gates:** see the pull request. data-coverage.py before (main, a79b81212, with #3613) and after: `.bss` 0x8934 bytes in 34 files to
0x88b4 in 33.
