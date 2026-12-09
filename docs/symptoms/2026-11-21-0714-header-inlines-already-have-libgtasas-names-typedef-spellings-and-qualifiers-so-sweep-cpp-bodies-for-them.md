# Header inlines already have libGTASA's names, typedef spellings and qualifiers, so sweep .cpp bodies for them

Family: tools

**Symptom:** the typedef (typ, #3670), qualifier (qul, #3674) and local-name (lnm) sweeps found their leads in .cpp
bodies, and you wonder whether the in-class header inlines carry the same debt.

**Try:** they don't. hty (no PR) ran lnm's per-variable pairing over p3d's 1,028 compared header inlines (p3d's prelude
v4, #3574: our in-class definition spliced into Android's header through `-ivfsoverlay` and compiled with r15c through
Android's own .cpp, with `__attribute__((used))`), against libGTASA's weak symbols. The 283 named variables (249
parameters and 34 locals, in 52 headers) all fall inside our header's definition lines, so our text was what got
compiled. The result was 0 typedef pairs, 0 qualifier differences, 0 name differences and 0 parameter-count
mismatches. Every parameter and local had the same name, type spelling, qualifiers and order as libGTASA's DWARF. A
spot check of nine header inlines outside the set, against libGTASA's out-of-line DWARF (`llvm-dwarfdump --name`), all
agreed too: `CPedStats::GetPedStatInfo(int32 nStatType)`, `CJoySticks::ClearJoyInfo(int JoyNumber)`,
`CVector::FromMultiply(const CVector &, const float)`, `CMatrix::CMatrix(float s)` and others.

The headers were written from Android's headers, whose declarations libGTASA's DWARF matches, and v4r (#3579) had
already taken the 51 header and constructor parameter renames. So a type, qualifier or name sweep needs only the .cpp
bodies. The kit is in `~/.cache/gtasa-pc/fm/hty/kit/` (`hnsweep.py`/`hnrun.sh`).
