# VC10 moves the same chain as cl 13, so a layout difference both compilers share is the source's

Family: flow

**Symptom:** a draft whose CFG and block bodies are the original's, with only some blocks in another order, and every
source form tried giving that same order. You wonder whether the original's compiler differed for this unit: another
`cl` build, other flags, or a different front-end path.

**Try:** compile the draft with VC10 (`tools/dual.py <src> <addr> --nonmatching --diff`) and compare its block order with
Steam's function, walking both CFGs from the entry. If VC10's CFG is Steam's and VC10 moves the same blocks against Steam
that cl 13 moves against the compact exe, then two different compilers, from 2002 and 2010, agree on both texts. So the
difference comes from the source, not from the 2005 build's compiler or flags. Seen in `CRoadBlocks::GenerateRoadBlocks`
(`4629e0`, Steam's `467280`). Walking both CFGs from the entry, with pad-only and jump-only blocks skipped, pairs VC10's 49
blocks with Steam's 50 edge for edge, with every jcc sense the same. The only difference is the outer else's
`bGenerateDynamicRoadBlocks = false` and the script road block behind it: Steam's blocks 21 to 25 sit right after the
node loop's latch (`inc edi; jmp`) and before the paired search, exactly where the compact exe has them, while VC10 puts
them last, before the epilogue, as cl 13 does. The game exes can't settle it another way: both the compact and 1.0 exes
have no Rich header (the DOS stub is zero up to `e_lfanew` 0x80, and their linker version is 7.0). The Rich headers
inside the 1.0 exe belong to SecuROM's embedded DLLs (13.10.3077 and 3052, 2005 timestamps). Steam's lists VC10 (16.00.40219)
objects with libraries from VS2008 SP1, VC6, 13.00.9178 and 12.00 + Processor Pack 9044 (tool 48, RenderWare's stamp).
VC10 also lays out ours as cl 13 does with the paired search moved after the script road block behind a `goto`, so
neither compiler follows the text order here.
