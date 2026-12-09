# CPathFind::TestForPedTrafficLight and TestCrossesRoad dual

Both were drafts whose comment put all their differences down to the crack. #1491's run had them as "both differ", and
Steam's 450d70 and 4510d0 have the same byte-sized flag test as the compact exe, so that part is the source's. Reading
the flag as a bitfield member gives it with both compilers, and both functions are recorded dual. pathfind.h keeps
Android's `UInt8 *` for `pAdjacentNodesFlags`, as everything else using it matches with that, so the two functions cast
to a bitfield struct of our own: FAKEMATCH #1503, which says what the header change would need.
