# 2026-11-15: asm4, game drafts (list A, after asm2): measured requirements, no new match

**Done:** carried on asm2's half of the game drafts, measuring each one's exact need with the logging compiler before
trying a no-code probe or a tagged form for it. None reached the original's bytes; each draft's comment now has the
measurement (comments only, no code change):

- `CCarCtrl::UpdateCarOnRails` (436540): DirVec2's operand order is the late temporaries' count alone. A false flag's
  dead block adds no code but still numbers C2's temporaries (new symptom 2026-11-15-2109); 95 dead statements after
  the status test move the seed to tv2047 with link2 past the 1024 wrap, and the function goes from 13 to 2 masked
  instructions (19 bytes). Left: Interp's fstp against DirXb's movsx, a scheduler readiness gap. The probe is a
  measurement, not a form.
- `CAEBankLoader::readAudioStreams` (4dfe30): in the NumBytes-first order pSound has to be coloured before Size (160
  against 336, Size taking eax on an all-zero tie), or Size needs an ecx preference. KeepIt, bDebug dead defs and eight
  restatements leave it.
- `CAEBankLoader::UpdateVirtualChannels` (4e0450): line 361's late sum ranks the CSE'd base load (tv303) over the slot
  offset (tv301); the original needs the slot's temporary made after the base's. KeepIt and dead-def probes leave the
  numbers alone.
- `GetMovieMedia` (4e7990): KeepIt, two equal constant defs, a known-false second def and a twice-using dead reader all
  fold invalidTrack to `mov ax`.
- `CVehicleModelInfo::PreprocessHierarchy` (4c8e60): KeepIt at the second loop's NULL test keeps no variable for the
  zero-compare admission.
- `rwD3D9RasterCopyQuad` (4caae0): the colour log shows srcTopRaster split, its outer piece picked with ecx already
  held by an interfering range. Measured only.

Claimed and released with nothing measured: `CRunningScript::ProcessCommands1900To1999` (46b460).

**Learned:** the bDebug join that outlives the demanded-bits pass (#2626) also outlives the late-temporary numbering,
so a dead block is a no-code way to add temporaries ahead of a line, but only upward, and in steps that jump by pools.
It turns a "count" hypothesis into a yes or no in one compile. KeepIt holds a locals-class number but does nothing for
a constant's propagation, a zero-compare admission or a CSE temporary's number.

**Next:** UpdateCarOnRails needs a source with about 62 fewer temporaries ahead of the wobble and the Interp schedule;
readAudioStreams four more pSound def/uses in the join block, or an ecx preference for Size, with no code.
