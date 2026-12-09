# 2026-11-13: CWorld::GetIsLineOfSightClear matches (ch11)

**Done** (#174, Game/Core/World.cpp):

- `CWorld::GetIsLineOfSightClear` (56a490, 4432 bytes) matches. Its last 9 bytes were the place of one `fnstsw`; a
  second pair of brackets round DiCo's numerator gives the original's schedule (FAKEMATCH #1766).
- `CWorld::ProcessLineOfSight` (56ba00), still a draft: the same brackets, 2850 to 2841 bytes off. Its comment has
  what the original's registers say about its loops, and five loop forms measured with the brackets in.
- `CWorld::TestForBuildingsOnTopOfEachOther` (563950): read, unchanged. Its comment already covers what the dead
  stores need, and nothing there is a form anyone would write.

**Learned:** a bracket pseudo-instruction after a float result has the result's latency, and with a second one after
it the next x87 push comes out as if it waited for the result, in a block of any length
(docs/symptoms/2026-11-13-0732-a-second-bracket-after-a-float-result-...). A named float local's value and a `(float)`
cast count as brackets for this.

**Decided:** the double brackets, tagged, over a local with an invented name: three forms match and nothing in the
binary says which was written.

**Next:** ProcessLineOfSight needs StartTileX in ebp from its Floor to the `+ 1 - 60`, CurrentYTile in memory only and
NextYTile in ebp afterwards. Running the loops on CurrentYTile and StartTileX (which the original's slots say it does)
gives CurrentYTile ebp instead: the allocator's log for those three ranges is the place to look.
