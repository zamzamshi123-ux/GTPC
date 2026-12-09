# 2026-11-18: fm-2538, `_rxChaseDependencies`'s cluster reads (FAKEMATCH #2538), notes only

**Tried, tag kept.** `_rxChaseDependencies` (80f0d0, `src/RenderWare/src/pipe/p2/p2dep.c`) matches with the inlined
propagation's first loop reading `cluster`/`cluster2` through `node->nodeDef->io.` and the duplicate error naming
`cluster2->name`. Android's text (`iospec->` reads, `cluster->name`) and fourteen variants of it were compiled with
`try-func.py ... 80f0d0 --symbol __rxChaseDependencies`. None matched:

| Variant on top of Android's text | bytes off | diff lines |
| --- | --- | --- |
| Android's text as it is | 721 | 309 |
| `const RxIoSpec *iospec` | 721 | 309 |
| `iospec` declared at the top of the function, assigned in the `do` | 721 | 309 |
| inner `k` loop as a `while` with `k++` at the end | 721 | 309 |
| `_IoSpecSearch4Cluster(&node->nodeDef->io, ...)` in the outputs loop | 762 | 320 |
| last loop (input requirements) through `node->nodeDef->io.` | 733 | 309 |
| both of the last two | 747 | 313 |
| error names `iospec->clustersOfInterest[k].clusterDef->name` | 730 | 318 |
| error names `cluster2->name` (alone) | 476 | 207 |
| `cluster2->name` + `const iospec` / + `iospec` at the top / + `while` / + `cluster2 == cluster` | 476 | 207 |
| `cluster2->name` + search through `node->nodeDef->io` | 703 | 302 |
| `cluster2->name` + last loop through `node->nodeDef->io` | 739 | 309 |

**What the original does.** It computes `iospec` (`lea ecx, [nodeDef+20h]`) into its slot and reads the bound through
it. The clusters array, though, comes from `nodeDef` itself (`mov esi, [edx+24h]`, with `edx` = `node->nodeDef` still
live), not from `[iospec+4]` as Android's text compiles. So the clusters' address expression in the source starts from
`nodeDef`. No `iospec->` form gets VC6 to rebuild it from there: declaration place, `const` and loop shape don't move
it. Moving `iospec`'s uses elsewhere in the function to `node->nodeDef->io` doesn't either. That leaves `nodeDef`-rooted
text, which is the tagged form, or a macro that expands to it. Neither the RW 3.6 headers under `deps/rw36` nor
Android's SDK headers have such a macro.

**The SDK object.** `rwcore.lib`'s `p2dep.obj` (RW 3.6, the PC revision) has the game's bytes but only `.debug$S`
stamps and `.debug$F` frame records, with no line numbers. So it can't say which text the PC revision had. libGTASA's
columns come from Android's later revision. The tagged form could well be the 3.6 source as written, but nothing on
disk shows that, so the tag stays.

**Left.** Nothing more to try without another source for RW 3.6's p2dep.c text.
