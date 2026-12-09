# 2026-12-03: Building, QuadTree, Frontend_PC, Gangs and ClothesBuilder on the one precompiled header (#4885, pch1)

**Done:**
- **Building.cpp** reads Pools.h after its `<ios>` block, not on its second line. precompiled_building.h (precompiled.h
  + Placeable.h + Pools.h), its creator and its project entries go. The original's layout is the evidence, so the line
  is untagged, with a comment: Building.obj has CPools::GetBuildingPool's copy (403df0) after LOCALE.H's ___dummy
  (403de0). Read after the C++ header, Pools.h's records come after ___dummy's in the unit's own IL. This is the first
  extra header whose effect turned out to be just a unit's include order.
- **QuadTree.cpp, Frontend_PC.cpp, Gangs.cpp and ClothesBuilder.cpp** leave the maths, empty and short headers. Each
  gets back the include it read for its IL before incB (2026-12-02): Route.h (FAKEMATCH #4415), Pad.h ahead of
  Frontend.h (FAKEMATCH #4361, Frontend.h's comment as before), and Ped.h (FAKEMATCH #4331). Those headers still have
  other units, so they stay for now. The three issues are reopened.

**Measured, and what doesn't fold yet** (one full build each, on origin/main 69d10b12d):
- Collision.cpp on precompiled.h: CColLine(), CMatrix's copies and CCollisionData's accessors are out of order
  (411a30-411b20).
- entryexits.cpp: CRect's and CEntryExit's copies come after Vector2D.h's (43e020-43e110). In one `.pch` Rect.h's
  records always follow Vector2D.h's.
- script.cpp: Pad.h's EnableControlsScript and CTimer's two copies are out of order (463340-4633e0).
- CustomBuildingDNPipeline.cpp: CBMATFX_GET/SET_PASS_CFG have to sit in the unit's IL between the precompiled
  DecompressTranslationFloat8 (`.pch` 0x6f3d) and CustomEnvMapPipeMaterialData::GetfEnvScaleX (0x8eb8). Read at line 3
  they're at about 0x23f, and after d3d9.h still too early. After d3dx9math.h (alone, or through d3dx9.h) they're at
  0xfcba, too late: d3dx9math.inl's D3DXMATRIX bodies span the whole window. Only an IL-only include of about
  0x6d00-0x8c00 bytes ahead of line 3 would place them, with no header named by anything.
- TaskAttack.cpp: CBoundingBox::SetBoundOffset (61c1a0) comes with ColModel.h's other copies, where Entity.h brings
  ColModel.h in, long before WeaponInfo.h's copies.

The offsets come from scratch `kit/ilmap.py` (il-dump's compile, ilrec's records, and a function that calls the
inline so that gl names it).

**Gates** (on origin/main 69d10b12d): see the PR.

**Next:** TaskAttack with WeaponInfo.h ahead of PedGroup.h. Then the multi-unit headers, one unit at a time, and
NO_PCH_UNITS.
