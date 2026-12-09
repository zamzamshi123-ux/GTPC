# Only a unit's first delete of a class waits for its scalar deleting destructor

Family: order

**Symptom:** cl 13 emits a function out of the unit's order, at its end, and nothing in it is a precompiled inline: it
has a `delete` of a class with a destructor. AEPCTrackLoader.cpp in address order (the original's 4e0930-4e0d20) put
`CAETrackLoader::ReadTrackHeader` (`delete stream`, a CAEDataStream) last instead of fifth, and so the object asked for
`lstrcatA` before `lstrcpyA`, which were the IAT's last 2 slots out of the dump's order under `link7.py` (lnk5). What's held is
the first function in the unit that deletes the class. The scalar deleting destructor (`??_GCAEDataStream`) comes out
right after that function is parsed, and the functions after it that delete the class inline it and stay in place. In a
scratch compile with `GetDataStream` (also `delete stream`) defined ahead of ReadTrackHeader, GetDataStream is held to the
end and ReadTrackHeader comes out fifth. That's the original's order, as GetDataStream is its last function (4e0d20).

**Try:** when a function with a `delete` comes out last, look for another function of the unit that deletes the same
class and that the original has later (or last). Define that one first, in Android's order if Android has the file. In
AEPCTrackLoader.cpp, Android's AEMP3TrackLoader.cpp order (Initialise, LoadStreamPackTable, LoadTrackLookupTable,
GetDataStream), with PC's ReadTrackHeader and isCurrentAudioStreamAvailable after it, gives the original's order (Initialise
waits too) and the same bytes. The IAT then has the dump's order (`link7.py --compare` refuses nothing).
