# 2026-11-13: VC6's scheduler log on rw6's camera and matrix FAKEMATCHes (rw7)

**Done:** with the scheduler lines of PR #2296, read what the extra nodes are in `CameraSync`'s inlined
`CameraBuildPerspViewMatrix` (7ee5a0, #2291), and looked at `MatrixMultiply` (7f12f0, #2275). `RwMatrixRotateOneMinusCosineSine`
(#2287) and `_rwMatrixIdentityError` (#2274) were claimed by zsrv's t5 minutes before, so they were left alone (a note
on each says the log exists). No code changed: CameraSync's FAKEMATCH comment now says what the log shows.

**Learned:**
- CameraSync: against the header's macros the matching form has 12 more nodes (186 against 174 in its big block), all
  paren nodes, one per product of the four macro expansions, between the product's `fmul` and its store or `fadd`.
  Every text that gives a product two parens matches (the named float, one more bracket pair round the product, a
  `((RwReal)(...))` cast); a bare cast gives one and is 43 bytes off. The same texts in `CameraBuildPerspClipPlanes`
  (7ee740) take it from 11 bytes to 1251 or 167, so the extra node is probably in CameraBuildPerspViewMatrix's own
  source, not in the SDK's macros. Its scale statements' brackets round the camera's members are paren nodes after
  the member's `fld`, which hold the multiply back a cycle (32 to 258 bytes off without any one of them).
- `CameraBuildParallelViewMatrix` (7ef1f0) with the same extra paren per product gets the original's integer tail
  (RwMatrixOptimize's pushes among pos.z's loads), and loses two dot products' term order (23 -> 26 bytes). A search
  of 20736 forms (0-2 bracket pairs round each scale statement's members and products, both operand orders, both
  pos.x and pos.z forms, either two-paren macro text; `mass7.py`) found none under 22 bytes, so it stays a draft and
  nothing was changed.
- MatrixMultiply's differences are the commute order only: two regions, no integer instructions to place.
- Each bracket pair round float arithmetic is its own paren node (symptom of the same time).

**Helpers:** `/tmp/claude-1000/-home-almamu-Development-Projects-gtasa-pc-matching/77371225-d804-4e4b-b349-f2e93d4f0dfd/scratchpad/rw7/`:
`lc.py` (a logging VC6 compile with a listing), `sch.py <log> <function> [brief|nodes|order|all]` (a function's regions,
nodes and issue order from the log), `mass7.py` (rw6's mass.py with stock VC6), `tfv.py` (variants through try-func).

**Next:** the rest of rw6's list (CameraBuildParallelViewMatrix's operand order with the extra nodes in, the
d3d9 and tristrip drafts).
