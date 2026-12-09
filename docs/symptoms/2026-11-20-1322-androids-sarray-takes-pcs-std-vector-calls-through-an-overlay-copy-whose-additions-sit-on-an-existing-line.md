# Android's SArray takes PC's std::vector calls through an overlay copy whose additions sit on an existing line

Family: tools

**Symptom:** our PedAttractor.cpp loops use PC's `std::vector` (iterators, `begin()`/`end()`, `erase`, `push_back`,
`clear`; see the `std::vector` row in decompiling.md), and spliced into Android's file, which has `SArray`, they don't
compile. All 13 of its iterator functions (5ebb00 ... 5ef980) were left out of the sweeps.

**Try:** give our compile alone a copy of Android's `SArray.h` with PC's names, mapped over the real path with
`-ivfsoverlay`, and put the additions at the end of a line that's already there, so every later line of SArray.h keeps
its number. Mark them `nodebug` (and `always_inline`) so they add no inlined records to the DWARF. p3e (#3588,
`fm/p3e/ovl/SArray.h`, listed per function in `kit/ovl5.txt`) appended this to `n()`'s line:

```cpp
unsigned int n() const { return numEntries; } typedef Type *iterator;
    __attribute__((nodebug, always_inline)) Type *begin() { return dataPtr; }
    __attribute__((nodebug, always_inline)) Type *end() { return dataPtr + numEntries; }
    __attribute__((nodebug, always_inline)) Type *erase(Type *it) { Remove(it - dataPtr); return it; }
    __attribute__((nodebug, always_inline)) void push_back(const Type &x) { Add(x); }
    __attribute__((nodebug, always_inline)) void clear() { Clear(); }
```

(one line in the file; broken here to read). All 13 then compared. It is the same overlay technique as the header
inlines ([11-20-1050](2026-11-20-1050-header-inlines-compare-through-a-vfs-overlay-of-androids-header-and-a-body-scoped-char-macro-keeps-8-bit-texts-columns.md)),
used to add an API rather than to replace a body.
