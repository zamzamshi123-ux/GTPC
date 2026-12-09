# 2026-11-14: can SecuROM's rewriting be reproduced from cl's bytes? (sr1)

The user asked whether we can infer how the protection rewrote the game's code well enough to reproduce it, using the
SecuROM SDK headers they found and the final exe. Bytes only: no game binary was run, and SecuROM's VM bytecode and
runtime section weren't analysed.

**Done:**
- Took the 203 (cl, compact) pairs: the 193 dual and 10 equivalent functions. cl's linked bytes come from
  `build/gta_sa.exe`, which links the dual functions from `src/`; the equivalent ones come from the object, with their
  relocated fields filled from the compact. Each pair was aligned as `try-func.py --equivalent` aligns it, and every
  difference was classified. Eligible forms were counted in the pairs, in the 957 rewritten functions that match byte
  for byte (where the compact is cl's), and in untouched code. The rule table is in
  [the symptom](../symptoms/2026-11-14-2207-securoms-re-encoding-is-a-deterministic-reassembly.md).
- Compared the compact with the cracked exe's `.HOODLUM` copies (SecuROM's own output) to tell SecuROM's changes from
  those of our base's maker.
- Wrote a prototype `rewrite(cl_bytes, address)` in scratch (about 250 lines of Python on capstone: re-encode
  ModRM/SIB/immediates by the rules, then lay out the branches again) and measured it.

**Learned:**
- SecuROM's re-encoding is a deterministic reassembler: base and index swapped, zero displacements dropped (but `ebp`'s),
  `cmp r8, r8` as `38`, `test r, r` with its fields swapped, 16-bit immediates as `66 83`, the bytes a `jmp` skips as nops,
  and branches laid out again. Each rule covers every eligible instruction. The 957 matching rewritten functions match
  because their rewritten bytes hold none (cl emits them all over untouched code: 7,025 swappable `[base + index]`,
  1,825 `[esp + 0]`, 662 16-bit immediates, 382 `3a`).
- The prototype gives the compact's code for 164 of 192 moved pairs: all 144 functions our base copied from `.HOODLUM`
  unchanged, and 20 of the 48 it re-assembled. That's 99 whole slots, plus 65 whose bytes after the `ret` are the cracked
  exe's there. It also gets 11 of 11 patched pairs, and leaves all 957 matching functions alone. The 28 misses are all in
  functions where SecuROM had inline sequences that the maker collapsed: near branches across a sequence, long pushes,
  dropped nops, 470510's folded `cmp`, and 49af10's `shr ebp, 0`.
- Which instructions became sequences (about 5% of the pushes, calls, `mov reg, imm` and absolute operands) has no
  predictor that I found: not their kind, their position in the function, or how many a function has.
- **Markers:** none. `Ma0WyG1km` (or any 4 bytes of it, or `eb 0e Ma`/`eb 18 Ma`) is in none of the cracked, compact or
  Steam exes. The `eb 0e`s inside functions are ordinary short jumps over code. Each of the 203 pairs' slots is cl's code
  rounded up to 16, with no room for a 32-byte pair of markers, and the 296 matching moved functions are cl's byte for
  byte. So the source had no SECUROM_MARKER blocks in these functions. SecuROM chose them itself: all 500 moved ones are
  in 401000-49d310, 20% of the functions there, which looks like a quota of 500 taken from the start of `.text`.
- Moved bodies in `.HOODLUM` keep their slot's address mod 16 (500 of 500). The vacated slots hold SecuROM's stubs, and
  all 708 patched instructions' `jmp`s go into them.
- The drafts in rewritten functions (26 patched, 1 moved) don't change: none of their differing instructions is one a
  rule covers, so what's wrong there is the source.

**Decided:** docs only, as asked. The prototype stays in scratch. A tool or build step that runs it would let 164
more moved functions be linked from source in the matching build, next to the 296 that already match (460 of the 489
moved functions with source), along with the 11 patched ones tested. But the 65 that need the cracked exe's bytes after the `ret` would make that build depend on
`deps/game/gta_sa.exe`. The 28 sequence functions would stay equivalent or dual whatever we do. Whether that's worth a
pass over cl's objects in `build.py` is the maintainer's call.

**Next:** if the maintainer wants it, a `tools/securom.py` re-encoder, tested as here against the pairs and the matching
rewritten functions. It could be followed by an oracle version that reads the sequence sites from `.HOODLUM`, to see
whether the maker's collapse is deterministic too (not tested).
