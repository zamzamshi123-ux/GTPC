# 2026-11-09: the rest of InteriorManager_c

**Done:** the six functions #194 had left, from Android's source: the constructor and destructor (`5984c0`, `598580`, the
compiler's own, from the class's members, with their unwind funclets), `IsInteriorEffectVisible` (`sub_598690`),
`PruneVisibleEffects` (`sub_598a60`), `GetVisibleEffects` (`sub_598d80`) and `Update` (`598f50`). No FAKEMATCHes, no header
changes.

**Learned:**

- The placeholders are in another order than Android's file: `sub_598d80` calls `sub_598690` and `sub_598430`
  (`AddSameGroupEffectInfos`), which makes it `GetVisibleEffects`, `sub_598690` `IsInteriorEffectVisible` and `sub_598a60`
  `PruneVisibleEffects`.
- `Interior_stuff_ctor` and `Interior_stuff_dtor` (`597fe0`, `597ff0`, listed under `InteriorLounge.cpp`) are
  `InteriorGroup_c`'s implicit constructor and destructor, which the manager's constructor hands to `__vector_constructor`.
- `IsInteriorEffectVisible` reads the model's col model once for both corners: it needs
  `CBaseModelInfo::GetBoundingBox` inline in the file, as `Entity.cpp` and others define it.
- `GetVisibleEffects` tests `!infoFound` before the room left, and `PruneVisibleEffects` keeps an effect with
  `if (n <= reqd && distSq <= maxDistSq) numEffects += n; else culled = true;`, Android's test turned round (its `||` of
  `>`s gives `je` where the original has `jp`).

**Next:** more chunks.
