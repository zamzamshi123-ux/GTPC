# 2026-11-14: idapool, what opens a pool of 32 C2 numbers

**Done**
- Read C2's symbol allocator in IDA (cl 13's C2.DLL, a copy) and hooked it in the logging compiler, which printed each
  pool as it opened, each symbol made and each one freed. The rule is in symptom 2026-11-14-2001-*: five classes share
  one counter, and a class opens a pool of the next 32 numbers only when its own pool is full and nothing is on its
  free list. A number moves by 32 exactly when some class crosses a multiple of 32 ahead of it.
- `CTrain::ProcessControl` (6f86a0): the static-frame test now brackets each `MagnitudeSqr()` read, as CAutomobile's and
  CBike's matched tests do. libGTASA's row 1428 has its multiply at column 77, which only the bracket gives. Same bytes on
  main. Under the if/return `GetPosition` (getpos2's branch) the two paren nodes are the pool it was missing: the
  temporaries had 1 free number when the locals pool holding the bend's and the end's split members opened, so 2 nodes
  put that pool at 2048. 6f86a0 matches there with try-func against the original.
- `CCarCtrl::UpdateCarOnRails` (436540): notes only. The wobble's `tv`s are the late class's, 928 up. Two fewer pools
  need 34 fewer early temporaries, or 2 of those and 22 fewer locals-class symbols at their peak. None of these changed
  the pools: a member store for either SetMoveSpeed, Interp unbracketed, no `Result`, the status test as a block.

**Learned**
- The early passes' temporaries count the whole function's IL nodes, and few are freed before the late pass, so a node
  anywhere moves the late `tv`s once it crosses a boundary. The late `tv`s, the ones the deciding commute lines print,
  come after all of those pools.
- A getter costs about 5 early temporaries and one local whether its return is bracketed or not: the "unbracketed getter
  opens a pool" observation was this boundary.
- Probe signatures: unused locals matching only at exactly 32 mean a locals pool; node probes matching from a small count
  on mean a temporaries pool with that much slack.

**Next**
- 436540: look for what in the original makes ~34 fewer early temporaries (the ten FindLinkPointer expansions cost about
  94 each) or 22 fewer inlined parameters at the inliner's peak, without moving the seed's late index by more than 10.
- Other drafts whose probes matched in bands of 32 (6feda0, 575130, 6b9250): measure each class's slack at the deciding
  pool with the kit (`/home/owner/.cache/gtasa-pc/ida/pool/`) before counting nodes.
