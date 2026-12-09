# 2026-11-16: masked reads of FlyingControl and GenerateRoadBlocks (mA)

**Done**
- Read `CVehicle::FlyingControl` (6d85f0) and `CRoadBlocks::GenerateRoadBlocks` (4629e0) with registers and stack slots
  both masked, checking every immediate and every compare's operand order against the original.
- 6d85f0: 64 -> 20 (rank-drafts). One statement was wrong: the Harrier lift in the helicopter arm passes
  `&matrix.up` to 40fe90, the float-first `operator*`, so it is `CMaths::Sin(a) * GetMatrix().GetUp()`, not Android's
  `vecLift * CMaths::Sin(a)` (libGTASA's DWARF has two `_ZmlfRK7CVector` entries on that line, 3950). That fix alone
  gave 23 and put every register in place. The three speed-damping denominators went to libGTASA's left-associated
  order (4135/4143/4151's columns: the `+` at 45 ahead of the products, then res * x at 76 and the second `*` at 97),
  23 -> 20.
- 4629e0: the masked read finds no statement, immediate or compare difference. Leaving out relocations, our
  instructions and the original's are the same multiset. All 1127 bytes come from #2806's layout move.

**Learned**
- 6d85f0's register gap (pPad in edi rather than ebx, nType and the accelerate-minus-brake temporary rotated) came from that one
  statement, not from colour priorities. Three passes of colour-log work (ch11, symnum, dC) had looked for it in the
  allocator. A statement difference far from the registers that differ can still be what moves them. So read a draft
  masked before any colour log, as PASS 19 (c) says.

**Next**
- 6d85f0's last 20 are all x87 order: the Dodo's vecRudderArm copy and its two dot products, one fmul after
  MagnitudeSqr, the autogyro's `DotProduct(vecAirSpeed, vecRotorUp)` (x, z, y in the original) and the `add esp, 4`
  before `Max(-1.0f, ...)`. Swapping DotProduct's arguments changes nothing.
- 4629e0 is #2806's jmp to the chain head. Nesting the body under `if (IsRegionLoaded)` in place of the `continue`
  changes nothing either.
