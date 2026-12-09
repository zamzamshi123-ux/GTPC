# 2026-11-19: symptoms from the DWARF and enum passes (doc)

**Done:** went through the rules the agents of 2026-11-18/19 wrote into their notes for #3395, #3396, #3397, #3398,
#3400, #3402 and the rwdw2 batch (no PR), checked each against docs/decompiling.md and docs/symptoms, and wrote the
uncovered ones up from the merged diffs and the passes' result tables:

- [a global made file-static keys its initialiser by its C name](../symptoms/2026-11-19-0610-a-global-made-file-static-keys-its-initialiser-by-its-c-name.md) (#3398);
- [a `__real` row right after a file's named constants can be the next one](../symptoms/2026-11-19-0610-a-real-row-right-after-a-files-named-constants-can-be-the-next-one.md) (#3395);
- [libGTASA's declaration lines place a RenderWare file's statics](../symptoms/2026-11-19-0611-libgtasas-declaration-lines-place-a-renderware-files-statics-and-vc6s-numbers-follow.md) (#3396, #3402; the cl 13 contrast is a note in it);
- [the location lists pick the access path among r15c variants](../symptoms/2026-11-19-0611-among-r15c-variants-with-libgtasas-code-the-location-lists-pick-the-access-path.md) (#3396);
- [a tagged pad can be retuned to let a backed form in](../symptoms/2026-11-19-0611-a-tagged-pad-can-be-retuned-to-let-a-backed-form-in.md) (#3397);
- [token alignment gives false names at small values and across switches](../symptoms/2026-11-19-0612-token-alignment-with-androids-file-gives-false-names-at-small-values-and-across-switches.md) (#3400).

**Decided:** three rules were already written up and got no file:

- a named-enum enumerator in a shared header is count-fragile, and a local typed copy in the using file is the fix
  (#3400's `ANIM_QUAD_PED`): decompiling.md's row on 20 `AnimationId` enumerators moving
  `FinishedPlayingScannerDialogue`, with TaskInterior.cpp's `const AnimationId ... = (AnimationId)325;`;
- a class-scope enum in Events.h moves count-fragile code elsewhere and a file-local one doesn't (#3395, PedGroup 5f8180
  and `LoadHandlingData`): [11-09-0704](../symptoms/2026-11-09-0704-an-enum-in-a-shared-header-moved-another-files-locals.md)
  and decompiling.md's `AESoundManager` row;
- libGTASA's RenderWare has no D3D9 code (rwdw2): decompiling.md's row that Android's `mbr` files are its OpenGL driver
  (from 11-06-1519), and [11-14-0414](../symptoms/2026-11-14-0414-libgtasa-rows-give-the-rw-sdks-guards-flags-and-loop-shapes.md)
  for PlaneSectorStreamRead being another revision.

**Next:** fold these with the rest when the folder next passes ~20 files.
