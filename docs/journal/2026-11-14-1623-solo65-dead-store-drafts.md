# 2026-11-14: the two dead-store drafts, 563950 and 455000 (solo65)

**Done**
- `CWorld::TestForBuildingsOnTopOfEachOther` (563950) and `CPickups::RenderPickUpText` (455000) came free at 16:15,
  so I took both. In both, the original keeps stores to locals that nothing reads. Neither matched, and both comments
  now say what was measured.
- 563950: a reader in a zero-trip loop (`while (0)` or `for (k = 0; k < 0; ...)`) keeps the vectors' copies and the
  next pointer in esi, which no dead call managed before. That's 0x77 bytes against 0x80, or 0x7e with an
  address-taken index. Neither puts the two positions in one slot, and the index's store stays inside the loop.
  Also tried, none better: a by-value getter, volatile vectors (cl drops those too), inlines taking the vectors by value
  or by reference with the dead loop inside, an address compare, a dead memcmp.
- 455000: the same reader gives the dead WeaponType store as volatile did (33 -> 26), but in its own slot and with the
  arm still last.

**Learned**
- Stores whose only reader is in a zero-trip loop are kept, and they don't cost the reload that a dead call forces
  (docs/symptoms/2026-11-14-1623). So the original's reader was removed late. Its text is still unknown.

**Decided:** both stay drafts. The `while (0)` isn't the original's text, so it isn't kept.

**Next:** in 563950, the form that puts both positions in one slot and hoists the index's store.
