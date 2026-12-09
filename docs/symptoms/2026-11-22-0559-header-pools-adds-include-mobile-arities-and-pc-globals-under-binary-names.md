# header-pool's adds include mobile arities and PC globals ours has under the binary's names

Family: tools

**Symptom:** a count payment built from `header-pool.py`'s `add` rows looks easy on paper, but much of the pool isn't
PC's. Pricing CPools::Save/Load's inline move for #3751 (pcb), these rows ahead of PedGroup.cpp's key failed the check:
- ModelIndices.h's 89 `MI_*` adds. Most are globals ours already declares under the binary's labels, with Android's
  name in a comment (`miDocCraneCab0` is MODELID_CRANE_1, `miFish1s` is MI_FISH1S). Adding Android's name would declare
  one PC global twice;
- PedIntelligence.h's `CDecisionMakerTypes::AddDecisionMaker` and `CDecisionMakerTypesFileLoader::LoadDecisionMaker`
  with four parameters. Those are mobile's: PC's callers push three (ours notes it), so the 4-arity overload is a
  mobile signature, the same as Radar.h's DrawBlips/DrawCoordBlip family;
- data members (Vehicle.h's `m_remapTxdName`, `cachedTotalSteer`...), which change the layout unless a pad is replaced
  exactly;
- Task.h's `ABORT_PRIORITY_*`, the DWARF's enum in CTask (4), needs every use outside a task class qualified.

**Try:** before counting a row, check that ours doesn't already have the symbol under another name (look for "Android's
X" comments in our header) and that the arity is PC's (a PC caller's pushes, or a note in our header). Search the
remaining items exhaustively against `count-windows.py --shifts -32:31`'s map, one constraint per fragile unit that
reads each header (pcb's scratch solver did 2^17 subsets in a minute). Then measure the winner's cost with `il-dump.py`
before writing it.
