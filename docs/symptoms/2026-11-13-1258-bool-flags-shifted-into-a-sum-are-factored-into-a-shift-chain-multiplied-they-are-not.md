# Bool flags shifted into one value are factored into a shift chain; multiplied, they aren't

Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-14.

Family: order

**Symptom:** a value built from several 0/1 flags ORed together, where the original works out each term with its own
`shl reg, n` (or `lea reg, [reg*4]`, `lea reg, [reg + reg]`) and ORs it into one register, but cl gives a single chain of
`shl eax, 1; or eax, ebx; shl eax, 1; or eax, ...` (the terms sorted by their shift and the shifts factored out).

**Try:** write each term as a multiplication by the power of two instead of a shift: `(GetUnduckable() * 4)` for
`(GetUnduckable() << 2)`. cl 13 factors a chain of `<<` terms but not one of `*` terms, and lowers each product to the
original's shift or `lea`. `CAESoundManager::Service` (4f0000), PlaySound's flags argument: 568 differing instructions
with `<< n`, 346 with `* n`, the flag block then the original's term for term. (Android's own comment there already
notes that its arm64 code can't tell the two spellings apart.)
