# 2026-12-02: what the matching build still takes from config/ and Python; #4476's residue is 0 and now measured in-tree

**Done:**
- An inventory of everything the matching build (Compact and Normal, ld and `link7.py --matching`) takes beyond cl 13,
  VC6, ML 7 and LINK 7.0, posted on #3736 (7351247532), with new sub-issues #4816-#4822 (response file, LIB archives,
  LIBCMT alignment, six source weak externals, HASP4 as one object, NMake makefile, post-link rulings).
- `link7.py --compare` now ends with two measurements (#4476):
  - `copy_order`: from LINK's map, each object's functions (inline copies and own functions) in LINK's order against
    the original's addresses, and those outside the longest increasing run.
  - `residue`: the code's bytes that differ after every pass, split into bytes in functions LINK puts elsewhere,
    pointers to them that moved with them, and what's left.

**Learned (main 7f8949b15):**
- LINK's image differs from the compact exe in 206 bytes, all in `.text`. 188 are in 5 functions of 3 objects that LINK
  lays out in another order than the original's: IplStore's GetTranslate/GetLodDistanceUnscaled, streaming's
  EmptyStreamingFunction0/GetBoundRadius and carai's GetTimeStep. The other 18 are rel32 calls to them. **0 bytes are
  left**, so #4476 has no residue of its own and closes with #4475.
- `source_order`'s census says 0 and 0 on the same tree. It orders an object's own functions alone, and only asks
  whether a copy falls inside its object's span, so a copy out of order within its object, or an own function out of
  order against the copies, never shows. `copy_order` counts what LINK actually did.
- `build.py --link7` still writes the whole ld script (config/matched, labels, data, aliases) only so that
  `script_reference` can give LINK its object order. LINK joins 9 names by weak externals: 3 are HASP4's undecorated
  imports, and 6 are source declarations that differ from their definitions.

**Next:** #4475's three rows (IplStore, streaming's head, which zsrv's user ruled blocked, and carai). Then the
inventory's plan: #4816 first.
