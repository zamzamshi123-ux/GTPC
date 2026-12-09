# 2026-11-16: epsites, Android's element pointer site by site (#2836's lever) over the drafts and the tags

**Done:** scanned every game function for an Android element-pointer or reference local (`T *p = &arr[i]`,
`T &r = arr[i]`, or a getter's result) that our text spells differently: by index where Android has the pointer, the
pointer where Android indexes, or a local Android lacks. Each candidate was scored site by site with try-func or
rank-drafts (single flips, every pair, greedy).

**Changed (bytes unchanged):**

- `CSkidmarks::Render` (720640, FAKEMATCH #2732): the dead debug block keeps one counter-indexed store, not two. Since
  fm2 made `vert` the DWARF's one pointer reassigned, either store alone is exact. The switch reads Android's
  `aSkidmarks[C].Type` again. With no dead block at all, every pSkidmark/aSkidmarks[C] mix is unrolled (1184-1364
  bytes). Each of Android's other by-index sites alone is 24-540 bytes off, and of the 171 pairs only one stays exact:
  it swaps the two FadeOutTime spellings, so it's neutral. The tag stays, but now covers one store.

**Unchanged, measured:**

- `CProjectileInfo::Update` (738b20, #2820): the text already has Android's pointer at every one of Android's 50
  pointer sites. Scored with rank-drafts `--status matching`: Android's by-index RemoveFXSystem alone is 196 off, the
  DWARF's vecTestPos value alone 7, fx/fy/fz = 0 without the `if (1)` alone 10, and all three of Android's forms
  together 202. Starting from all three, no single pProjInfo site flipped to by-index helps (22-104 off). Flipping
  RemoveFXSystem back to the pointer gives 10, and nothing improves on that. No site mix trades the other two parts
  away.
- The drafts: those whose Android text has an element pointer (629920, 4c8e60, 5dad00) already spell it as Android
  does. The asm rules out a mix for two of them (see below). 5dad00 was g40's. No other draft's original has an
  explicit element pointer.
- `Resolutions` (745920): has no failure block with code, so the merged-duplicate-block lever (#2836's second) has
  nothing to work on. Its remaining difference is the mask's home store.

**Compiler finding** (symptom 2026-11-16-1400): on a fixed array, the original's first access shows the spelling. A test
file under cl 13 `/O2`, with `struct E { float a, b, c; int f; }; extern E gArr[32]; void g(int);` and three accesses
with `g(1)` and `g(2)` between them, compiles as follows:

- all through `p`: `shl esi, 4; add esi, OFFSET gArr`.
- by index first, then `p`: `lea esi, gArr[esi]` after the indexed read.
- `p` first, then any by-index site (read or store): the pointer folds completely, so every access is `gArr[esi + k]`.

So 629920's `add edi, offset m_aComboData` and 4c8e60's `lea ebx, [ebx*4 + ms_vehicleDescs]`, read through `[ebx]`
everywhere, are the pointer at every site. The slot sweep's rule holds too: with `s->arr[i]`, the base is reloaded
after each call, and `&s->arr[i]` isn't.

Table: nearmiss/epsites.txt. Kit: helpers/epsites/ (scan.py, rscan.py, gscan.py, tags.py, sites.py, sl.cpp, sl2.cpp).
