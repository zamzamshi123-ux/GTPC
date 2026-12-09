# Merged identical copies drop their block's locals, so a block-scoped DWARF local rules out a duplicated path

Family: locals

**Symptom:** a FAKEMATCH writes the same statements on two paths (an `else` copy, a nested block, a block round the
`if`), and every spelling compiled with r15c gives libGTASA's code, so the code can't say whether the original had
one copy or two. #2390's `pluginEnvMatStreamWriteCB` (5d8cd0): ours, an `else`, a nested block and a block round the
`if` all give libGTASA's 144 bytes.

**Try:** compare the DWARF's lexical blocks as well (spl3, #3480). When clang merges two copies of the same code, the
block left with no code loses its lexical block and the locals in it. All four two-copy spellings dropped `tempData`'s
block, where libGTASA declares `tempData` (line 1225) in one: mobile's revision has one copy, so the tag stays with
that stronger reason (and a NULL literal there is other r15c code, 148 bytes). The check uses no columns or
whitespace. A line-0 row is the other trace of merged copies ([11-14-0243](2026-11-14-0243-a-line-0-row-on-plain-code-is-two-copies-clang-hoisted-or-merged.md)).
