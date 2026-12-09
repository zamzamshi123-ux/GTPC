# 2026-11-16: asm13: ProcessLookAroundCam and ScanWorld match

**Done.** Ranked the 42 game drafts (`rank-drafts.py --part Game`, and again with `--stack`) and worked the closest
unclaimed ones.

- `CReplay::ProcessLookAroundCam` (45d760, 2 bytes) matches with asm11's second reading, `Dir *= 0.25f; CamPos +=
  Dir;`, plus Forward, Up and Right declared at the top of the `if (bAllowLookAroundCam)` block, keeping asm8's dead
  CamPos read (FAKEMATCH #2748 for all three). With `*=` the code was right and only Forward and Right swapped slots
  (18 masked), because the first block's FindPlayerCoors temporary fell into Right's slot; Forward and Right are
  address-taken, so declared at the top they're live from that block's start and turn it down, and it lands in Offset's
  and Dir's slot as in the original.
- `CWorldScan::ScanWorld` (72cae0, 4 masked, SecuROM-patched at one instruction our base restores) matches with
  brackets round the i == iHighestY arm's `Floor((leftValue - leftDelta))` (FAKEMATCH #2749): the bracket's `#615`
  pseudo-instruction is still in the list when the jump optimiser cross-jumps, so that arm's sunk match stops at its
  fsub and the outer else's arms merge first, as the original's layout needs. Accepting it showed the `ExtraBlocksX`
  and `ExtraBlocksY` labels were the wrong way round (ScanWorld compares the column with c815a8's array and passes it
  first to HitFunc, as Android's text does with ExtraBlocksX): the two labels are swapped in the bss asm, and
  `SetExtraRectangleToScan` is back to Android's text (it stored Y into ExtraBlocksX to make up for the labels). That
  finishes worldscan.cpp (#314).

Unchanged, with notes in their comments: `Resolutions` (745920; late-folded selects on the mask still narrow, and
asm10's dead block with a byte reader is the coloured form), `FindWeaponLockOnTarget` (60dc50; the latch tie can't come
from pool's lifetime), `PreprocessHierarchy` (4c8e60; `whatif` finds a two-change list order, no liveness lever).
`sub_45d060` and `Process_DW_BirdyCam` (51b850) were read and released with nothing tried that isn't recorded.

**Learned.** docs/symptoms/2026-11-16-0210-*: a bracket in one copy stops a sunk cross-jump at the bracketed
instruction; and declaring address-taken locals earlier makes them live with an earlier block's temporaries, which
moves where the packer puts those.

**Next.** The bracket lever fits any draft whose last difference is which part of a float tail a `sunk` merge takes.
The liveness lever fits frame drafts where `frame-model.py show` says a variable joined the newest slot it could share
and the original's has it one slot further down.
