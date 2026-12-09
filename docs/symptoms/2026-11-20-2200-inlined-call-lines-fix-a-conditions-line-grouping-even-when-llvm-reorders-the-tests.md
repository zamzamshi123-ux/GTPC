# Inlined call lines fix a condition's line grouping even when LLVM reorders the tests

Family: flow

**Symptom:** a condition of four tests over two values (two emptiness tests, two region tests) that ours and Android's
text group differently, and the order of libGTASA's compiled tests can't settle it, as LLVM is free to reorder them.

**Try:** read the `DW_AT_call_line`s of the inlined calls in the condition. LLVM can reorder the tests' code, but each
inlined record keeps the line its call was written on
([11-20-1529](2026-11-20-1529-r15c-puts-an-inlined-calls-call-line-where-the-call-starts-and-a-merged-ldrd-on-the-second-arguments-line.md)).
`CPathFind::TakeWidthIntoAccountForCoors` (44da30, pathfind.cpp) has its two inlined `IsRegionLoaded`s on 6021 and 6022,
one per line, with the `||` at 6021:22, `pNode1`/`pNode2` at function scope (6024/6025) and the body at depth 1
(6027:11). Ours had one node per line already, nested; Android groups the emptiness tests on one line and the region
tests on the next (`if (!Node1.IsEmpty() && !Node2.IsEmpty())`, then `if (IsRegionLoaded(Node1) &&
IsRegionLoaded(Node2))`), which would put both calls on one line. So the original tested each node on its own line, and
the function-scope pointers and depth-1 body make it an early return
([11-20-2155](2026-11-20-2155-r15c-keeps-androids-nested-blocks-so-a-dwarf-function-scope-local-with-depth-1-rows-is-a-flat-early-return.md)).
nst2 (#3630) spliced it under r15c (every column equal but one line's spacing) and landed it, same bytes:

```cpp
    if (Node1.IsEmpty() || !IsRegionLoaded(Node1)) return;
    if (Node2.IsEmpty() || !IsRegionLoaded(Node2)) return;

    CPathNode *pNode1 = FindNodePointer(Node1);
    CPathNode *pNode2 = FindNodePointer(Node2);
```

Another use of the call lines, ordering two arms, is
[11-20-1708](2026-11-20-1708-two-arms-that-inline-the-same-callee-are-ordered-by-the-inlined-records-call-lines.md).
