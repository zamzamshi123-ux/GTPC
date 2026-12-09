# 2026-11-14: solo7, the inline-verdict scan and the follow-footsteps ControlSubTask (#267)

## Done

- **Scan.** Every game draft outside RenderWare, Audio, the script units, WaterLevel, Sprite, StencilShadows,
  Events, Camera and zsrv's vehicle and collision files, compiled once each with the logging compiler and a listing,
  and its call targets compared by address with the original's asm (labels mapped through config/functions.csv,
  config/matched and config/aliases; unwind funclets' deletes and register calls set aside). Where the counts differ
  by an inlining verdict: AddAcquaintanceEvent (606ba0, BadlyLit's constructor), the follow-footsteps ControlSubTask
  (695090, `operator-`), AddToPopulation (614720, PlaceCouple), PlayBackThisFrameInterpolation (45f380, ScaleAll),
  CustomPipeRenderCB (5d9900, D3D9RenderNotLit and sub_5daac0), CProjectileInfo::Update (738b20,
  GetRandomNumberInRange(0, 100)) and ScanForCollisionEvents (604500, a DotProduct in a test with an empty body). All
  but 695090 already have the verdict and its scores in their comments. Everything else, ScanForCollisionEvents's
  extra MagnitudeSqr call aside (the same test), calls the same functions as the original as often.
- **ControlSubTask (695090): 68 differing instructions to 20 (masked), still a draft.** The loop's point goes through
  `pos`, so `operator-` gets two locals, scores 11 and inlines as the original's does (symptom 2026-11-14-0107);
  Android's `GetSize() >= 2`; and the end stores CreateSubTask's result in pNewSubTask, as the original's shared
  return reads that slot. Left: the original keeps i in ebx from the top with no slot and loads pPed into ebp per
  block, where cl keeps pPed in ebp throughout.

## Learned

- An argument that is an inline call's result adds 3 to its callee's `early`; a local the asm copies it into is the
  form that brings a site one or two over the limit under it.

## Next

- 695090: the allocator's choice of pPed over i for the callee-saved registers (the colour log has pPed at -51 and
  i at 24 with only scratch registers left).
- 45f380: why case 5 of the 19-case switch is colder (frequency about 0.15) than case 1 (0.42).
