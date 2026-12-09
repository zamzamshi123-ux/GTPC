# An if whose arms are laid out the other way round: libGTASA's line numbers say which arm the source had first

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.

Family: flow

**Symptom:** a large draft whose code is right block by block, but an `if`/`else` comes out with its arms in the other
order: the original falls into the arm the draft jumps to, and every block after it is shifted, so the diff looks
structural from there on. `CWorldScan::ScanWorld` (72cae0) had Android's `if (i == iHighestY) { ... } else { ... }`
in its row loop, twice, where the original falls into the general case and jumps (`je`) to the i == iHighestY one.

**Try:** `lines.py` in ../gtasa-android: clang may lay the arms out either way, but the line numbers of each arm's rows
keep the source's order. In libGTASA the general case's rows are on lines 315-335 and the i == iHighestY case's on
341-351 (and 370-390 against 396-406 for the right side), so the general case is the `then` arm and the test is
`if (i != iHighestY)`. With both turned round, and two other changes the line table showed (a store made inside a
do-while, line 326, and compares written with the running value first), 1764 bytes differ to 1001, 195 instructions by
shape to 26.
