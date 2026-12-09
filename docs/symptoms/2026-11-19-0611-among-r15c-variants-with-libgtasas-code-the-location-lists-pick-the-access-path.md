# Among r15c variants that give libGTASA's code, the location lists pick the access path

Family: tools

**Symptom:** a RenderWare FAKEMATCH reads a value through another path than Android's text, and every spelling compiled
with r15c gives libGTASA's code, so the code can't say which one the original wrote. #2538's `_rxChaseDependencies`
(80f0d0) read the clusters of its inlined `_PropagateDependenciesAndKillDeadPaths` through `node->nodeDef->io` where
Android reads them through `iospec`: 16 r15c compiles of p2dep.cpp (Android's and fifteen others) all gave libGTASA's
2552 bytes.

**Try:** compare the DWARF as well: Android's `tools/dwcmp.py ... --inlined` compares the inlined callees' location
lists with libGTASA's, and the rows' columns go with them. Only one of the 16 gave libGTASA's (#3396):

- `iospec` has no location at all in libGTASA, nor has the inlined `_IoSpecSearch4Cluster`'s. Android's text, which
  reads the first loop's bounds and clusters through it, gives it one (lr+0x20). It's still declared
  (`RxIoSpec *iospec = &node->nodeDef->io;`), but with no read through it in that loop it gets none: reading the j
  loop's bound through `node->nodeDef->io` too is what removes it.
- the cluster read has two rows in libGTASA, 530:35 and 530:57, and `cluster2`'s is 541:61. They come out exactly with
  the initialiser on the line after the declaration (Android's aligned `cluster     = iospec->` gives one row):

```c
for (j = 0; j < node->nodeDef->io.numClustersOfInterest; j++)
{
    RxClusterDefinition *cluster =
        node->nodeDef->io.clustersOfInterest[j].clusterDef;
```

VC6 matches that text, so that part of the tag went. Only the `for` lines' own columns stay 1 or 2 off (spacing inside
them, which VC6 doesn't see). The other part, `cluster2->name` for `cluster->name` in the duplicate error, stays tagged:
clang gives the same code and DWARF for both.
