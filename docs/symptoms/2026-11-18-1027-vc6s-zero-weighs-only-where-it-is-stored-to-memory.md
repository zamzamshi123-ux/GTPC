# VC6's zero weighs only where it's stored to memory

Family: locals

**Symptom:** the original keeps the constant 0 in a register over a stretch of compares (`cmp esi, ecx`, `cmp [esi +
18h], ecx`), and ours compares with `test r, r` there. Initialising more locals to 0 there seems a natural way to give
the zero more references.

**Try:** count the zero's references block by block before changing the source. In VC6's colour log (`uses id=1 tv0
refs=N`, with the block's source lines added by a scratch hook at `10707b6e`, the block at `[esp + 30h]`), on
`_TriStripStripTris` (759790, hd37, 2026-11-18):
- a compare against 0 is `refs=0` in every block;
- so is 0 given to a register-candidate local (`bestSize = 0;`, `currentAttempt = 0;`), and zeroing dead locals
  adds nothing at all;
- only a store of 0 to memory counts: an array element or structure field (`binListArray[0].head = NULL`,
  `meshOpFreeLists.edgeFreeList = NULL`), an address-taken local, or a field through a pointer (`->prev = NULL`,
  `->stripLen = 0`). A `volatile` local's `= 0` counts too, but with code.

So a run of compares against 0 gives the zero no weight. Only a memory store of 0 in or around those blocks can keep
it in a register there.

An address-taken local only counts if its address survives into the IL, that is, reaches a call. A local's address
given to a static helper that VC6 inlines (`TriStripBest(&bestSize, ...)`, size 37), `(void)&bestSize;`, a pointer to
it that's only dereferenced, or a one-field struct for it all give the plain local's IL: its `= 0` is still `refs=0`
(hd38, 2026-11-18). So before guessing that a local was memory in the original, check the exe for an address of its
slot pushed to a call.
