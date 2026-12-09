# 2026-11-29: #3751 (cpo6) the third precompiled header, maths only, for IplStore, Collision and AnimBlendNode

**Asked:** the user accepted wp6's lever 3 ("Accept, listed with evidence"; the maintainer, #3751). Land it the way
#4346 landed the second header: a third precompiled header holding only Maths.h, Vector.h, Vector2D.h and matrix.h,
and a MATHS_PCH_UNITS list in tools/build.py for IplStore.cpp, Collision.cpp and AnimBlendNode.cpp, each with its
evidence.

## Done

- **src/Game/precompiled_maths.h:** the four includes and nothing else. The text is wp6's `m_mvv2`, the one of the six
  texts wp6 tried (docs/journal/2026-11-29-0140-wp6-*) that helps these three units and no other.
- **tools/build.py:**
  - MATHS_PCH_HEADER and MATHS_PCH_UNITS, beside EMPTY_PCH_UNITS, with each unit's numbers in a comment.
    AnimBlendNode.cpp leaves NO_PCH_UNITS; IplStore.cpp and Collision.cpp leave EMPTY_PCH_UNITS.
  - The second header's code now serves both headers. `second_pch_header(source)` names the header a unit uses in
    place of precompiled.h (the empty one, the maths one, or none).
  - `pch_text`, `empty_pch_digest(source)`, `empty_pch_flags(flags, source)`, `pch_flags` and `compile_key` take it
    from there. Each header's `.pch` is made by `/Yc` of PCH_UNIT into build/pch, under its own name.
  - bss-order.py needs no change: it already takes `build.pch_text(source)`.
- **tools/gen-ide.py:** VS.NET 2002's game project gets a `precompiled_maths.cpp` unit that makes `gtasa_maths.pch`, as
  `precompiled_empty.cpp` makes the empty one. A file of either list gets `/FI` and `/Yu` of its own header
  (`build.second_pch_header`). ide/ is regenerated: the new unit, the three files' settings, and the header in every
  project's file list.

## Numbers (main d488e073d, after #4359)

| | copies | own | LINK 7 image | patched | `.bss` |
|-|-|-|-|-|-|
| main | 199 | 4 | 53,677 | 52,132 | |
| this | **195** | 4 | **53,247** | **51,702** | the same in all 473 objects |

- AnimBlendNode goes 1 → 0: InitSlerp comes in.
- IplStore goes 4 → 2. CMaths::Min, CVector() and CVector2D(const CVector &) come in, and CPlaceable::GetPosition goes
  out.
- Collision goes 3 → 2: CPlaceable::GetMatrix comes in.
- `.text` in place goes 0x41ff9a → 0x42036c, and objects at the original's address 817 → 818.
- The build matches, and so does the ld relink.
- **Count rooms:** only the three units' objects differ from main's. I compared every object's sections (all but
  `.debug*`) and its symbol names, and none of the three is count-fragile. So the change costs 0 symbols in every
  window.

## Next

- What the original's `.pch` for these units held beyond the maths headers is still unknown. Placeable.h wasn't in it:
  GetPosition goes out, and CSimpleTransform::GetTranslate stays out.
- Collision's operator/ and CColLine() stay out.
