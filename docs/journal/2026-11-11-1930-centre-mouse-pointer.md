# CMenuManager::CentreMousePointer

## Done

- `CMenuManager::CentreMousePointer` (57c520, #182) matches. The last two halves go through a second `POINT`
  (`HalfScreen.x = RsGlobal.screenWidth / 2;` and so on, then `lastMousePos.x = HalfScreen.x;`). The original's 0x10
  frame is Point and that POINT, and its `fild`s convert the halves from the POINT's slots.

## Learned

- A frame the original makes bigger than cl does, with integer stores and an `fild` from the same slot, can be an
  integer local that holds the value before it's converted. Float locals for the halves (35 to 20 bytes) and two
  `int32` locals (20) didn't give it. Point itself reused for the halves was 8 bytes off. A second `POINT` matched.
- The sweep with float locals (docs/journal/2026-11-11-1900-font-locals.md) found the 20-byte form first. That's what
  pointed at the halves.

## Left

- Nothing for 57c520.
