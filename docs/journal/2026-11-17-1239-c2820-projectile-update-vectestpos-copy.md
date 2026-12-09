# 2026-11-17: c2820, CProjectileInfo::Update's three FAKEMATCH parts re-measured; vecTestPos gets its GetPosition

## Done

`CProjectileInfo::Update` (738b20, #2820) still matches, and one tagged part is smaller: `vecTestPos` is now
`pProj->GetPosition()`, line 819's DWARF-backed inlined GetPosition, where it had no value at all. Only the sum's
`+ m_vecMoveSpeed` (column 56) is still dropped. The other two parts are unchanged, and the function comment now records
what was tried (each variant was scored with `tools/rank-drafts.py --status matching 738b20`, masked lines off):

- **FX removal through pProjInfo:** constant-first compares at each of the function's 35 compare sites, one at a time,
  from both the tagged form and Android's `gaProjectileInfo[i].RemoveFXSystem` (196). None moved that 196, and none gave
  the tagged form anything new. Android's elasticity test order is 4 off, and its `numParticles` clamp is 348 off.
- **The initialisers:** every spelling of Android's values is 7 off: separate, one line, chained `fx = fy = fz`, `= 0`,
  `const`, a `const &` for vecTestPos, `+=`, or a single one of fx/fy/fz valued. A plain copy (`= pProj->GetPosition()`
  or `= pProj->m_vecMoveSpeed`) is exact, with fx/fy/fz bare.
- **The teargas `if (1)`:** an `&&` of the time and random tests (inner or with the type test), the time test in
  parentheses (`> (m_fTimeExpires - 17500)`, the issue's column idea), a one-case switch, the random number in a local,
  `if (active) { ... }` in place of the `continue`, and an `if` round the replay test: all 10 off, as without the
  `if (1)`. A ternary is 16 off.

## Learned

- The count that 738b20's moveVec Magnitude order depends on is arithmetic, not "a valued local": a CVector copied
  from a reference counts nothing, while `a + b` or a float constant counts.
- Dead `int zzN = 0;` probes put ahead of vecTestPos: Android's full form (the sum plus fx/fy/fz = 0, with the `if (1)`)
  matches at 7-15 and 24 probes (5 and 6 are 5 off). The tagged form matches at 0, 19 and 28-32 (17 and 18 are 5 off).
  The two windows have different shapes, so the four values aren't a fixed shift in probe units. A natural fix needs
  something the original has ahead of the rocket arm that ours lacks, and it can't be read off one shift.
- The issue's "dropping vecTestPos and fz's value also matches" didn't reproduce: fx and fy valued with fz bare is 7
  off.

## Next

- Read the DWARF (libGTASA.so isn't on this machine) for locals or inlined bodies between lines 806 and 856 that
  neither text has. If the original has something there that adds arithmetic, it could be the count that lets the sum
  and the zeros back in.
- The `if (1)` needs a real PC test ahead of GetRandomNumberInRange(0, 100). A test cl folds away still counts, so look
  for one the original could have had there (an owner or replay flag) that compiles to nothing.
- `tools/check-relocation.py`, the DWARF tools and the VC10 tools weren't run (no Steam exe, libGTASA.so,
  deps/compact or deps/vc10 here).
