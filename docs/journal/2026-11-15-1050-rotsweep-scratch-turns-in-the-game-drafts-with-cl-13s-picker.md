# 2026-11-15: the game drafts' scratch-register renames, lined up with cl 13's picker (rotsweep)

**Done:** a fresh `try-func --draft --diff` scan of the 73 game drafts (scan in `~/.cache/gtasa-pc/helpers/rotsweep/`),
then, with #2612's rothook, our picks logged and lined up against the original's registers for the rename-heavy
drafts not claimed in the six hours before: `CTaskComplexEnterCar::CreateNextSubTask` (63e990),
`CAEBankLoader::UpdateVirtualChannels` (4e0450) and `CStreaming::ConvertBufferToObject` (40c6b0). Notes only; no code
changed. 745920, 4dfe30, 4c8e60, 60dc50, 42de80 and 6e1a60 were held (claimed in the last six hours); 436540's renames
are the commute already described in its note.

**Learned:**
- 63e990: the first wrong pick is the ALIGN case's vtable load, the original is one turn further round from there to
  the slow drag's event lea (where a busy eax makes both take ecx), and the one extra pick has to come between the
  door-not-ready FINISHED arm's pPed load and that load in walk order, where the final code has nothing: a pick in code
  the cross-jumper deletes still turns the pointer (docs/symptoms, this time stamp). The bike path's own
  AfterSimpleCarAlign call is such a pick and gives the ALIGN load eax, but moves pPed out of ebx and has no libGTASA row.
- 4e0450: every rename follows from the address sum's order (slot + sound * 12 first): from it the picks replay to the
  original's registers, so the commute is the whole lever.
- 40c6b0: the original's first round-robin pick is the GetCdSize() * 2048 value (eax, copied to ebp) and its pBuffer load
  is coloured; ours picks pBuffer first. That's free5's colouring gap, not a statement. libGTASA's rows keep
  memInfo.start first and put size's code on memInfo.length's line; `memInfo.length = size = ...` changes nothing in cl 13.
- Most other drafts with renames (527fa0, 6aab50, 45f380, 604500, 58a330, 5d9900, 5dad00, 6669d0, 695090, 4b7cd0) have
  frame, colouring or layout differences ahead of their first rename, so their renames are downstream.

**Next:** 745920 once its claim is older than six hours (it needs one more pick at the flag test). Kit:
`~/.cache/gtasa-pc/helpers/rotsweep/` (vr.sh variant runner with picks, pmap.py pick-to-original map, scan).
