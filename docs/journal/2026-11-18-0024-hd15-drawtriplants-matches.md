# 2026-11-18: CGrassRenderer::DrawTriPlants matches (hd15)

**Done:** CGrassRenderer::DrawTriPlants (5dad00, #227) matches and is accepted, which finishes #227. It had been a
draft at 3 masked lines (sp3, #3094). It goes through two FAKEMATCHes, both new:
- #3136, a bracket round the bending's `variationBend * GetRandomNumberInRange(0.0f, 1.0f)`.
- #3138, sp3's outer loop as a `while` with TriIdx stepped twice. Android has a `for`, and libGTASA's latch step is on
  the header's line (242:3), which leans to the `for`.

`CGeneral::SetRandomSeed` replaces the draft's `srand`: libGTASA's DWARF has it inlined, and it gives the same code.
The alpha's if/else stays: libGTASA's rows have the test at 291 and the fade at 297, which fits it and not Android's
store-then-if (already reported as gtasa-android-matching#2423). The draft's long notes are cut down to what backs the
accepted text. The history is in the journals.

**Learned** (symptom 2026-11-18-0024): the last `commute` sort of the outer product has both factors at `105`, so the
hashes decide: right `bf65` (the pointer's `tv724` times 64), left `60fd`. For the left to win on hashes the tv would have
to move by hundreds, so no renumbering is near. The bracket puts back the `paren` that the earlier sorts had on the
inline's `num` and makes the left `106`.

**Next:** #3136 and #3138 stay open as cleanup.
