# CStats::GetStatID (dc2)

**Done:** `CStats::GetStatID` (`558de0`), Stats.cpp's first function and still asm with no row, written as Android has it
between `Init` and `GetStatType` (PC compares with 82, `MAX_FLOAT_STATS`). It matches, strings and `gString` included.

**Learned:** its two string literals move the symbol numbers ahead of `ConstructStatLine` (`55a780`), which then differs by one
`lea`'s base and index (symptom 0815). The #1259 pad at 11 instead of 10 makes the whole build match again.

**Decided:** kept the function where Android's file has it and left the pad alone, as the brief says: the pull request says
what flips and the pad count that fixes it, for the maintainer to re-tune.

**Next:** nothing more in Stats.cpp's run is free: `558e30` onwards is matched.
