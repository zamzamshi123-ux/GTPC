# 2026-11-14: solo19, the closest game drafts re-ranked; pluginEnvMatStreamWriteCB matches as two copies

**Done:** re-ranked the 99 game drafts on main with the masked sequence diff and went through the free ones under about
40 differences. `CCustomCarEnvMapPipeline::pluginEnvMatStreamWriteCB` (5d8cd0) matches: the copy and the write inside
`if (pData) { ...; return stream; }` and a second copy after it, which cl reduces to the original's branch round one
push. The fallback's spelling is tagged (#2390). `CPickups::RenderPickUpText` (455000) stays a draft, with a note.

**Learned:** the line table's columns give a statement's depth, and a body two tabs deep with no condition row can be
the arm of a test clang deleted (here because the other path passed NULL to an inlined copy that reads through it).
The masked count hides stack-slot swaps (IsApproachable's and DrawBlips' operand loads score 0 or near it), so the
byte count still has to be read beside it.

**Next:** the other select-shaped drafts (IsEnvirinmentMappingSupprted's movzx, Resolutions' `and ecx, 1; test cl, cl`)
for a copy of their own.
