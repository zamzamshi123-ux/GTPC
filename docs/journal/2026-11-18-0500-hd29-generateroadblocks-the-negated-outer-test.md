# 2026-11-18: hd29, GenerateRoadBlocks (4629e0): the negated outer test (notes only)

**Done:** for `CRoadBlocks::GenerateRoadBlocks` (4629e0, #54), I tried the one untried idea: the outer test negated
(`!FindPlayerWanted(-1)->m_nChanceOnRoadBlock || !FindPlayerVehicle(-1, false)`), with the store in that arm and the
dynamic part after it. The script road block follows it through a `goto` or a shared label. I measured each form with
`rank-drafts.py`, raw and masked.

**Learned:** all eight shapes give the draft's bytes exactly: 74 lines, 0x952, and the same masked. They were an
if/else, the arm ending in a `goto` to the script label, the arm a bare `goto` to the store in an `if (0)` block after
the loop, the store after the dynamic part with a `goto` over it, the store as the unbraced then-arm, the dynamic part
ending in a `goto` to the script label, and `!(a && b)`. A sanity variant (`& 7`) moved the count, so the sweep does
compile each form. The flow graph these forms make is the draft's, and none of them leaves hd24's store copy after the
Width arm. I didn't run hd24's tuple dump, as the output is the same byte for byte.

**Decided:** notes only. Nothing is invented, so there's nothing to tag.

**Next:** hd24's remnant still needs an edge from the Width arm to a store copy that is gone by register allocation.
Moving the outer test's store doesn't make one. hd14's late-folding re-test is the shape left to check.
