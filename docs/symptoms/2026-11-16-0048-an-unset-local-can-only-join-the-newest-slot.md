# An unset local can only join the newest slot

Family: locals

**Symptom:** one load of a never-assigned local (`GapZ = EndOfRopeCoors.z - CarriedObjectCoors.z`) is at another
slot from the original's.

**Cause:** a local that is read but never set has no live range and one reference, so it's near the end of the frame
list and joins the newest slot of at least half its size (`frame-model.py`). It can't join an older slot unless it has
as many references as the vars that made the newer slots, and that many references change the slot's sort key.

**Try:** if the original's read is in an older slot, the original read another variable: 557530 matches reading
`RoofCoors.z` there (libGTASA can't tell the two apart, as both are undefined on that path, so it's tagged FAKEMATCH
#2739).
