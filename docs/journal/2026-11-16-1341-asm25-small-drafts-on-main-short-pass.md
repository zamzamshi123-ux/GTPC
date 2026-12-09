# 2026-11-16: asm25, a short pass over eight small drafts on main

**Done:** I took eight drafts in turn, each well worked already: AEBankLoader 4dfe30, AtomicModelInfo 4c4570,
VehicleModelInfo 4c8e60, PC_GrassRenderer 5dad00, babinwor 763310, replay 45d060, osw 745920 and d3d9raster 4caae0.
None matched. I tried new forms on four of them, measured with a masked sequence diff (relocations, absolute addresses
and jump targets masked), and added a dated note to each one's comment:

- **readAudioStreams (4dfe30):** I stored NumBytes first, as the original does, in four ways (chained with Size,
  `-=` on the member, the difference straight into the member, `Size -=` then the store). Each one brings back the
  BankOffset reload, but NumSectors then lands in the difference's own register with no `mov esi, ecx` copy: 67-104
  masked against the draft's 19.
- **sub_45d060 (45d060):** Right initialised at its declaration, CrossProduct given a literal Up, Right copied first
  and `Up = Up;` came out at 35, 74, 14 and 2. The last is the same code, so none of the four beats the draft's 2.
- **rwD3D9RasterCopyQuad (4caae0):** I wrote the target walk's entry test on the global itself, as an if/do-while.
  The test then reads ebx, as the original's does, but as `cmp [ebx], ebx`, so the parent isn't kept for the first
  step: 27 against 29. Six other walk forms gave the same code or worse.
- **SetupVehicleUpgradeFlags (4c4570):** I indexed the tables through pointer locals, read the prefix into a local
  in the loop test and added a dead first-entry test. All gave the same 87 masked, with the first NULL test still
  folded. Copying the table from a second one by memcpy gave 113.

I tried no new form on the other four, as their notes already rule out everything I'd have tried. VehicleModelInfo's
slot order and second-loop zero, GrassRenderer's three induction pointers, babinwor's round-robin lea picks and osw's
flag-test temporary are still open.

**Learned:** nothing new about the compiler. Each failure fits the mechanism already in its draft's notes.

**Next:** each draft's requirement is in its comment. Nothing here suggests a lever that would work on them as a group.
