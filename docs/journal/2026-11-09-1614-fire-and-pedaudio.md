# 2026-11-09: the rest of Fire.cpp and CAEPedAudioEntity

**Done:** took what was left of #155 and #124 after their releases.

- Fire.cpp (#155): `CFire::ProcessFire` and `CFireManager::Update` matched, as did the three drafts left before
  (`ExtinguishPointWithWater`, `GetNumFiresInRange`, `StartFire` for an entity) and `sub_539d50` (re-creates lost fire
  effects; CReplay::FinishPlayback calls it, no Android name). Update has two FAKEMATCHes (#1261): `GetRandomTrueFalse`
  written out, which cl won't inline there without `/d2inlT150`, and a written-out dot product.
- AEPedAudioEntity.cpp (#124): `AddAudioEvent`, `HandlePedHit`, `HandlePedJacked` and `PlayWindRush` (nullsub_266)
  matched. `HandleFootstepEvent` (18 bytes) and `Service` (77 bytes) are drafts; `UpdateParameters` stays the draft it was.
- Left in asm: 53bad0-53bb40 are Game.cpp's inlines (timer, LOD distance, script texture dictionary, wind modifiers,
  cover list), 4e3330-4e3510 are AEPedSpeechAudioEntity.cpp's (none referenced), and `~CAEPedAudioEntity` (5de920) with
  `IsInitialised` (5de980) sits in Ped.cpp's inline block, so it can only come from there.

**Learned:** PC's versions differ from Android's in places that matter: ProcessFire's player check sets fires
extinguishable, its light has no shadow coordinates and a different brightness, Update has replay and corona code
Android lacks (and uses R2/G2/B2, which Android declares unused), Service reads its tuning values from .data. Symptoms
filed for a per-path -1, a chained assignment, a constant placed before a call, two switch cases with one body each, and
the inline that needs `/d2inlT150`.

**Next:** Service's clamps (the constant-first comparisons together with MAX(lo, MIN(hi, x))'s re-test) and the
footstep switch's push order.
