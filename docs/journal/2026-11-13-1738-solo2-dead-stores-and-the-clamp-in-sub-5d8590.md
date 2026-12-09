# 2026-11-13: solo2, the dead-store drafts and sub_5d8590's clamp

## Done

- **Dead stores (563950, 455000, 68dc60).** Scanned the whole exe (capstone over build/gta_sa_original.exe) for a
  zero-extended `m_nModelIndex` (`xor r, r; mov r16, [x + 22h]`) followed by a stack store: only
  `CWorld::TestForBuildingsOnTopOfEachOther` (563950) and `CTaskComplexKillCriminal::CreateFirstSubTask` (68dc60) have
  one, both into a dead argument's slot, and the comments grep found no other draft with that symptom outside the files
  others hold. Steam's VC10 build of 68dc60 (it's in config/rewritten.csv) has the same dead store, so it's source.
  Compiled small test files with the logging cl at the build's flags: only a `uint16` argument or a `volatile uint16`
  gives the original's `xor`/`mov r16` and a dword store; every int32 form gives `movzx`, and every dead form tried
  (conversion, locals, switch, constant-index array, variadic or empty inline, `if (bDebug)` by value) leaves nothing.
  `volatile uint16` reproduces 68dc60's store and its register (80 -> 47 differing instructions) but not the layout
  of the shared `return NULL`, and it doesn't fit 563950 (stored every time round), so nothing was kept. 455000's
  WeaponType store is the same family but a plain dword; not compiled. Notes in each comment; symptom 2026-11-13-1738.
- **sub_5d8590 (#225)**: scanimm's `test ah, 1` against `test ah, 5` was the clamp at the end. `fV = MIN(fV, 0.1f);
  fV = MAX(fV, 0.0f);` gives the original's tests (`jnp` past the 0.1 store, `je` past the 0 store) and the threading
  past the second test; 24 -> 21 differing instructions. What's left is the known frame (the inverses' slots, fst/fstp).
- The other scanimm/scanframe hits outside held files (738b20, 4d47f0, 42de80, 801c30, 672080) are pairings of shifted
  instructions or are already explained in their comments.

## Learned

- A dead store's instruction form says the variable's type: `xor`/`mov r16` + dword store is a 16-bit value with a
  4-byte home; an int32 would be `movzx`.

## Next

- 68dc60: what 16-bit-typed home the original had (an inlined callee's `uint16` parameter seems the likeliest), and
  why its `return NULL` block sits after the partner loop.
