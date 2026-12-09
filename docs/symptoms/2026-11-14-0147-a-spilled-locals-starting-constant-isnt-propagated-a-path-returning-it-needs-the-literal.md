# A spilled local's starting constant isn't propagated: a path the original sends to the constant exit returns the literal

Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-14.

Family: flow

**Symptom:** a function returns `index` at its end, and `index` starts at -1 and lives on the stack (`[esp+10h]`, as a
loop writes it). The original has an `or eax, 0FFFFFFFFh` exit that the early failures jump to, and the end's own exit
(`mov eax, ebx` after `mov ebx, [esp+10h]`). In ours, one failure that comes before the loop could write index goes
through the end's exit and reloads index, which makes the function longer and moves every later branch target.
`CCopPed::AddCriminalToKill` (5ddeb0): written as libGTASA.so's line table lays it out (the health test at one tab
round only the search loop, the index test after it), it's 38 bytes off. All of the difference is the health failure's
path.

**Try:** cl doesn't carry `index`'s starting -1 through its stack slot to that path, so it can't fold `return index` into
the constant exit. A literal `return -1` on that path does it. Here it's `else return -1;` on the health test, which
matched outright. Such a return leaves no row of its own in Android's line table (clang merges it into the shared
exit), so the bytes are the only evidence for it.
