# 2026-11-14: a scan of every game draft's call nesting against Android's line table (lscan)

**Done.** Compared, for the 95 nonmatching cl 13 game drafts with an Android counterpart, the column of each call in
Android's line table (`../gtasa-android/tools/lines.py --cols`) with the call's depth in our draft, lining the calls up
by callee name in source order. Notes added to four drafts, no matches:

- `CCarCtrl::UpdateCarOnRails` (436540): SlowCarOnRailsDownForTrafficAndLights is at one indent (after the switch) and
  everything from Interp on is at two, inside `if (GetStatus() != STATUS_PHYSICS)`; written that way, the same bytes.
- `CCover::Update` (6997e0): the sector scan is inside `if (!FindPlayerVehicle(-1, false))`, and the object tests are
  one level shallower (`pObject && z > 0.95f` together); the same bytes.
- `CRenderer::ScanWorld` (554fe0): both frustumTri blocks are in braces of their own; the same bytes.
- `CAEPedSpeechAudioEntity::SetUpConversation` (4e3a00): a random call the draft discards is assigned in the original;
  the same bytes (cl drops the dead store).

**Learned.** Most column differences aren't structure: the original mixes tabs and spaces (a 4-space level, or
4 spaces plus a tab), indents switch cases one level, and PC has wrappers Android doesn't (RenderPickUpText's
`NumMessages >= 1`). The useful signal is an ISOLATED difference, one statement whose depth disagrees with its
neighbours'. Nesting that matches the original changes cl 13's code only where cross-jumping or tail merging decides
the layout (5d13e0's early return); early return against wrapping test in a void function's tail, braces round a block,
nested ifs against `&&`, and dead stores all compile the same.

**Next.** The scan is `/home/owner/.cache/gtasa-pc/helpers/lscan/scan.py <worktree> [addr...]`; its output, closest
drafts first, is `nearmiss/lines-nesting.txt`. Worth reading by hand for drafts whose gap is an exit's copy or a
block's place: the call-based scan sees nothing in functions with few calls (627600, 62e540).
