# 2026-11-12: CCheckpoints::Update matched through the function-wide count; four other drafts unchanged (na12)

**Done:** took na8's five closest drafts in FrontEnd, Renderer and RenderWare (driver/ included) for a search
elsewhere in each function. `CCheckpoints::Update` (7229c0) matches: Android's three plain `+=` for the adds, with
`distSq` and `sizeSq` locals in the type-7 and type-8 blocks' distance tests and `minZ` for the type-8 height test,
which compile to the same code and move cl 13's count. It's a FAKEMATCH (#2038), as nothing says the original had
those locals; the bracket round z's sum, the draft's earlier workaround, is gone. Unchanged, with notes in their
comments: `CMenuManager::AdditionalOptionInput` (5773d0), `RpClumpClone` (749f70), `assignindex` (80b5d0).
`_rpMatFXD3D9VertexShaderAtomicDualRender` (816a80) was claimed and read, but not tried beyond that, as its comment
already lists 864 combinations of the forms I'd have tried.

**Learned:**
- In Update, single-use float locals over values the code already computes count as much as stores do. A batch over all
  32 subsets of five such locals, with the adds in Android's form and with z bracketed, found three plain forms and one
  bracketed form that match (symptom 2026-11-12-1612-cl13-named-float-temporaries-...).
- AdditionalOptionInput isn't the same count: 1-4 stores to globals or 1-6 to members at the end of the function turn
  its second inlined CalculateMapLimits round as well and never fix the first, and locals change nothing. With na8's
  finding that deleting code gives the original's order, it looks like a size limit (symptom 2026-11-12-1612-cl13-
  additionaloptioninput-...).
- RpClumpClone: forms of the callback's no-frame arm and frame test that keep the code (`== NULL`, casts on the
  returns, the frame read through the macro twice, `newAtomic == NULL`) leave VC6's reloads as they were; inverted
  tests change the inlining.

**Decided:** accepted Update with the five locals, rather than the subset with fewer, as both distance tests then read
the same way; the issue says which subsets match.

**Next:** for AdditionalOptionInput, look for a construct that makes more IL than the code needs (a temporary object,
an expression written twice) and remove it. For RpClumpClone, the inlined RpAtomicDestroy's statements are what's left
untried.
