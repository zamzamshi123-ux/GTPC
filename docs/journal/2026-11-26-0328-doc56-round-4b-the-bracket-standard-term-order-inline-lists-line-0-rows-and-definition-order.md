# 2026-11-26: doc56, round 4b: the bracket standard, term order, inline lists, line-0 rows and definition order

**Done.** Docs for round 4b, the passes that followed round 4's column reconstruction
([doc55's entry](2026-11-26-0047-doc55-round-4-the-originals-text-from-libgtasas-columns-eight-issues-closed-one-reopened.md)).
No issue closed in 4b. Two tags got smaller, two units came closer to the original's order, and two forms now wait
on the maintainer.

| Pass | PR | Issues | Outcome |
|---|---|---|---|
| mem | #4166 (merged) | #2881; #2101 #2104 #2735 #2739 unchanged | FlyingControl's damping scale is `*=` through CVector's operator, as libGTASA's inline list shows. The dead statement went from 9 products to 8, and the tag stays |
| d3d | #4167 (merged) | #3039; #2167 #2462 #2892 unchanged | the join goto is gone, and the cube arms use one MACRO_START/MACRO_STOP macro. The two label sites stay tagged |
| ol0 | #4168 (merged) | #3750 | 86 to 84 out of place: World.cpp in libGTASA's definition order, Population.cpp's IsFemale written out. ClearActualBlip's rename is left to the maintainer |
| v6r | none | #2799 #2668 #3024 #2291 | the class model, a statement-0 term-order lead, and the scorer's relocation fix |
| b2w | none | #2799 | natural order reaches 4 lines off at best. Two forms with the normals' y-product last match with no volatile, posted for a ruling |
| l0s | none | #2303 #2820 #2672 #2686 #2864 #2970 #2721 #4010; #3750 | reverse and epilogue line-0 rows. Nothing near a tagged site, and four #3750 leads |
| aud69 | #4164 (merged) | #2356 #2751 (audit of #4160) | #4160 stands. Its decompiling.md correction was claimed but never made, and #4164 made it |
| aud70 | none | #2715 #2762 (audit of #4162) | #4162 stands: every bracket is needed and plain |
| aud71 | none | #3039 (audit of #4167) | #4167 stands. Only the X8R8G8B8 arm's wrapper decides the bytes. Whether an invented `#define` is an invented helper is left to the maintainer |

Open issues: 32, as at doc55's count (gh, 03:10Z). #2881, #3039, #2799 and #2291 are open, and #3750 stays open.

**Learned.** One file per finding in docs/symptoms, all 2026-11-26-0320:

- *The bracket standard* (aud65, aud68, aud70). The columns back a bracket's position, never its count. Bracketing that
  is the SDK's own macro text (rwplcore.h:4718's `((a)->x)`) is honest. Being needed for the bytes doesn't make a
  bracket a pad: nesting or a padding count does.
- *VC6's ranks and term order* (v6r, b2w). A product loads its higher-class operand, a temporary's class being its
  number mod 4. A product's class is (loaded + 2 × other) mod 4, and an exact tie in a sum takes the later term. A
  leaf bracket at a nonzero offset forces that operand's load. Blend2Weights' normal x can't be ranked in natural
  order, and term order can do it. v6r's statement-0 lead was a false start (b2w). Also the scorer's LSREF/REFSYM fix
  for functions with relocations.
- *Inline lists* (mem). An inline only libGTASA has, on a line whose neighbours have no rows, is an operator the
  original used. The compound operator moves cl 13's late numbers like an early-temporary pad.
- *Line-0 rows* (l0s). A reverse row means Android writes an exit in more places, and it can come from BranchFolding.
  Line-0 epilogues mean another return structure. Folded steering forms leave nothing for the rows to show.
- *Holds and definition order* (ol0). Needs-nothing functions come out first, then the late inline batch, then the
  waiting functions. libGTASA's definition order places what the model can't. A call to a later-defined function holds
  its caller even when the callee compiles to nothing. The block-structure lead moved nothing by itself.
- *The cross-jumper's wrapper* (d3d, aud71). VC6 keeps the later arm's copy once that copy is inside a do/while(0), and
  only that arm's wrapper matters. Also the inliner's node costs.
- *Docs corrections are checked* (aud69). A PR that claims to correct decompiling.md has to change it.

Updated: 11-26-0033's rank file (#2799's "8" wasn't readable; b2w's state), counts file (pointer to the standard) and
clean-up file (aud68's verbatim dot-product text), 11-26-0159 (aud71's narrowing), and 11-20-1528 (the final return
after the `else` matches, from #4168).

**Decided.** Nothing new was tagged or untagged here. The bracket standard is what the three audits applied, now
written as one test.

**Next.**

- #2799: the maintainer's ruling on b2w's Form A and Form B (term order x, z, y in the normals).
- #3039: whether D3D9CUBEFORMATSET, an invented `#define`, counts as an invented helper. Its skip path's copy written as
  code is 28 bytes off, on an eax and edx choice.
- #3750: ClearActualBlip needs nullsub_343 renamed CRadar::SetRadarMarkerState in config (the maintainer's), and
  PedMICanBeCreatedAtThisAttractor's other line-0 epilogues are unexplained.
- #2167: whether the SDK's `static __inline` style is accepted for one clearer.
- #2739: CRope's copy-initialised CMatrix (705 and 707) is untried under cl 13.
