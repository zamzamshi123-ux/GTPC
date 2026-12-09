# 2026-11-22: #3750 (inl1) tools/reorder.py, the definition-order search as a tool

**Done:** folded ord's and ord2's scripts (the splitter with ord2's `extern "C"` fix, the `/Zd` line reader, the
hold-back model and its neighbour-limited search, the out-of-place count, the config/ name check and the guard
renames, and the keep-or-revert loop) into `tools/reorder.py`, documented in
[docs/decompiling.md](../decompiling.md#linking-with-link-70) (kind 1). It runs the compiler only through
`try-func.py` and has no shell parts, so it works on Windows too. It reproduces ord2's hud.cpp of #3777 (12 out of
place to 3, the same two `?$S16`/`?$S17` guard rows renamed in hud.csv, with another order of the same count) and
QuadTree.cpp's 2. A dry run over the 70 smallest files still out of order found one more: gangwars.cpp, 2 to 1,
which is in. No byte changed; every gate passed.

**Learned:** the model isn't exact, so one search's order isn't always the best the compile gives: on QuadTree.cpp
the neighbour search predicts no gain and compiles to 3, while the full search (every function at every place)
predicts 3 and compiles to 2. So the tool compiles the neighbour search's order, the full search's and the plain
address order, and keeps the best that passes try-func. The other 69 small files came out no better than they are,
which is the header-inline hold-back of #3751, not order.

**Next:** #3751, the inline copies that come from another object than the original's.
