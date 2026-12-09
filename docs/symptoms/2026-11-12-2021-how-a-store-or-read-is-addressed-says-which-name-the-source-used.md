# How a store or read is addressed says which name the source used

Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-15.

Family: locals

**Symptom:** a function only matches with one field read or written through a pointer local and another through the
array it points into (`pSkidmark->NumPoints` next to `aSkidmarks[C].NumPoints`, `m_LocTrisTab[i].m_pPrevTri` next to
`pLocTri->m_V1`), and it was tagged as a FAKEMATCH because Android uses one name throughout.

**Try:** read the original's addressing before calling the mix a workaround, as cl 13 shows the name in three ways:

- **A fixed address in one arm** means that arm has a store of its own through the array: cl folds `arr[i]` when the
  arm's test fixes `i` (`if (i == 0) m_LocTrisTab[i].m_pPrevTri = NULL;` stores to `m_LocTrisTab + 50h`), but not a store
  through a pointer local, nor a ternary, which becomes one select and one store. `CPlantMgr::ReloadConfig` (5dd780)
  stores both loops' `i == 0` links to fixed addresses, so its if/else links through the arrays are the original's, and the
  second loop's other fields take Android's `pEntry` with no change in the bytes (#636).
- **A read scheduled above a store** was written through the store's own name: cl moves `aSkidmarks[C].NumPoints` above
  `aSkidmarks[C].Status = 2` (another field of the same element), but not a read through `pSkidmark`, which may alias it.
- **Two loads of one field** mean two different names: a second read through the same name shares the first's load (or
  register), so the original's two separate memory compares in `CSkidmarks::Update` (7205c0) are one read through each.
  With the first test above the store and the second a compare of its own, only `aSkidmarks[C]` then `pSkidmark` match
  (both through the array 86 bytes off, both through the pointer 88, the other mix 8): Android's DWARF has the
  `pSkidmark` its text leaves unused (#583).

A pointer kept as a value of its own, where the folded member would be reached through the base (`[pos + 4]` against
`[matrix + 34h]`, `add eax, offset aGarages` then short displacements), shows the original had the pointer, but not that
it was a local: an inline returning the address gives the same code, so that alone doesn't take a tag off (#1712, #779).
