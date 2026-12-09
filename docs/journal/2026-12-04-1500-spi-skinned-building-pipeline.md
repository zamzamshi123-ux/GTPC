# 2026-12-04: the parachute keeps its skin pipeline (GTA_FIXES, from SilentPatch, spI, #5007)

**Done.** SilentPatch's "disable building pipeline for skinned objects (like parachute)" (its commit says it "fixes
parachute animations without having to edit the model"; SilentPatch for GTA SA, MIT, by Silent, used with his
permission), rewritten as plain source under `GTA_FIXES` in `CCustomBuildingRenderer::AtomicSetup`
(CustomBuildingRenderer.cpp).

**Cause, in our source.** When a clump model is loaded, `CClumpModelInfo`'s `SetAtomicPipeCB` gives each atomic for
which `CCustomBuildingRenderer::IsCBPCPipelineAttached` holds the building pipeline through `AtomicSetup`.
`IsCBPCPipelineAttached` holds for any geometry with the day-night extra vertex colours, and `AtomicSetup` then sets
`CCustomBuildingDNPipeline`'s pipeline without asking what the atomic had. A skinned model with night colours, as the
parachute's is in SilentPatch's case, loses its skin pipeline (`rwID_SKINPLUGIN`'s) that way and is drawn as a rigid
mesh in its bind pose, so the parachute's animations never show.

**The change.** Under `#if defined(GTA_FIXES)`: `AtomicSetup` leaves an atomic whose pipeline is the skin plugin's as it
is, where it would have given it the day-night building pipeline, as SilentPatch does by wrapping that call. Every other
atomic gets the same pipeline as before.

**Overlap.** #5007's Animations item also names the parachute; this is the pipeline part of it (the Shadows line of the
Visuals list), and leaves the rest of that item alone.

**Next.** The other shadow items of #5007's Visuals list.
