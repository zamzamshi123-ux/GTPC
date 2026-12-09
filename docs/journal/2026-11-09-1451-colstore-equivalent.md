# 2026-11-09: Six CColStore drafts as equivalent (#5)

**Done:** `LoadCol(int32, uint8 *, int32)` (4106d0), `RemoveCol` (410730), `AddRef` (4107a0), `RemoveRef` (4107d0),
`IncludeModelIndex` (410820) and `RemoveColSlot` (411330) are recorded with `--equivalent`. Each was a draft differing only
in the base and index of `GetSlot`'s flag read, in functions the crack moved. `sub_410730`, `dummy_4107A0` and
`sub_411330` are those three by their compiled bytes.

**Learned:** recording the `CPool<ColDef>` constructor copy (410f80) as well rewrote the file's `operator new` alias and
broke the build (docs/symptoms/2026-11-09-1451-equivalent-pool-ctor-rewrites-new-alias.md), so it was taken back out.

**Left:** `GetBoundingBox` (no out-of-line copy found among the small subs) and `LoadAllCollision` (410e60, which the crack
didn't touch, so its swapped SIB byte is real) stay drafts; the pool copies and the rest of #5 are as before.
