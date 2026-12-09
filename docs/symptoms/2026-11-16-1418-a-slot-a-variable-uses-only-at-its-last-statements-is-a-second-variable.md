# A slot a variable uses only at its last statements is a second variable

Family: locals

**Symptom:** a big draft's frame is off almost everywhere (CamControl 527fa0: 0xb8 against 0xb4, 562 lines in
rank-drafts, 23 with the frame masked), and the frame model can't reach the original's grouping by reference counts
alone. Lining our listing up with the original (`frame-model.py original`, or by hand at one call) shows ONE local at
two offsets: the garage blocks' `posForCamera` is stored by the arms at [esp+64h], but the `posForCamera + doorDir * len`
result is copied into [esp+30h], the slot CenterOfDoorOne shares, and that slot is what SetCamPositionForFixedMode gets.

**Try:** the end value went into another variable, and with no new local in the DWARF's block it's one already in scope:
`TheCamPosition = posForCamera + doorDir * gLenFromDoor;` (a function-level vector, no location in libGTASA, so it's a
choice; tagged if accepted) took 562 to 19 at once. Then restore the DWARF's locals the text lacks, together as well as
one at a time: directionOfDoor1/2 in both garage blocks were neutral alone and 19 -> 12 together, and fixed an x87
spot (Magnitude2D) with no other change; Android's `CPed *PlayerPed` for an invented `int PedState` 12 -> 10.
