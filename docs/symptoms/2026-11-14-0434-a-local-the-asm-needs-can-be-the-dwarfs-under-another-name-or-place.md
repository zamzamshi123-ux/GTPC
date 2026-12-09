# A local the asm needs can be the DWARF's under another name, place or role

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.

Family: locals

**Symptom:** a matched function keeps a local that Android's text doesn't have, with a comment saying the asm needs it
(an earlier call, a register of its own, a stored-and-pushed float), and a scan by name finds no such local in the DWARF.

**Try:** read the whole DWARF listing (`tools/locals.py`), blocks included, for a local of the same type, and put ours
in its form. Each of these matched in the DWARF's form:
- `CGarages::PrintMessages` (447790): three `char *pText` in the three arms are one `pString: GxtChar *` declared at the
  top of the `if`'s block (the DWARF's line 3200, five after the function's) and assigned in each arm.
- `C_PcSave::PopulateSlotInfo` (619140): `pCorruptText` is the DWARF's `TempCorruptedMessage`, declared with the others
  at the top of the function.
- `CTaskComplexPlayHandSignalAnim::~CTaskComplexPlayHandSignalAnim` (61bdf0): `pBlock` is in the DWARF, in both arms;
  Android's text dropped it.
- `CPhysical::RemoveAndAdd` (542560): the last loop's block declares `pList`, `pNode` and `pOldInfoNode`, so the loop walks
  `pInfoNode` and the node to delete is a block-local `pOldInfoNode` (Android's text swaps the two names).
- the three `CTaskInterior*::ProcessPed` (676d30, 6772e0, 677920): our `angle` is the DWARF's one `heading`, given the
  angle and then limited (`heading = GetRadianAngleBetweenPoints(...); heading = LimitRadianAngle(heading);
  SetDesiredHeading(heading);`). Android's `heading = LimitRadianAngle(GetRadianAngleBetweenPoints(...))` is 29 to
  238 bytes off.

Where the DWARF has nothing of the type, the asm's shape isn't evidence on its own: docs/symptoms/2026-11-13-0008's
float locals in `CPopCycle::UpdatePercentages` and `COccluder::ProcessLineSegment`, taken as the original's from the asm,
aren't in the DWARF, and are tagged #2396 with five more like them (and #2397 for locals that order an argument).
