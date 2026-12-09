# 2026-12-04: the gang tags' count is loaded from a save (GTA_FIXES, from SilentPatch, spB, #5007)

**Done.** SilentPatch's "the savegame loading not loading the number of tags correctly" fix (SilentPatch for GTA SA,
MIT, by Silent, used with his permission; its changelog: "additional gang tags added through mods can now load from the
save file correctly"), rewritten as plain source under `GTA_FIXES` in `CTagManager::Load` (savegame_overlay.cpp).
SilentPatch points the call at 5d3da8 at `LoadDataFromWorkBuffer`, the function the call at 5d3dc4 takes.

**Cause, in our source.** `CTagManager::Load` calls `CGenericGameStorage::SaveDataToWorkBuffer(&ms_numTags, 4)` where
it means `LoadDataFromWorkBuffer` (Android's loads it): it copies the game's own count, the tags the IPLs added
(`AddTag`), over the save's in the work buffer, moves on 4 bytes, and loads that many alphas. With the original data the
two counts agree, so nothing shows. A save made with another number of tags (tags added or removed by a mod) loads the
wrong number of alphas, so `GenericLoad` doesn't find the next block's header where it reads it and fails the load
(`SLERROR_SYNC`).

**The change.** Under `#if defined(GTA_FIXES)`: the count is loaded with `LoadDataFromWorkBuffer`, as SilentPatch and
Android have it. The original call stays in the `#else`. The matching builds don't define `GTA_FIXES`: same bytes.

**Next.** #5007's list.
