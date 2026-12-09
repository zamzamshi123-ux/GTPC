# A column fit can prove Android's text is the original's, so an .rdata order that needs another read is the precompiled header's, not the source's

Family: data

**Symptom:** a unit's `.rdata` copies of a header's static const aggregates come out in the wrong order unless a
function reads a different but equal-valued constant. script9.cpp's `CTheScripts::AddScriptCheckpoint` reads its tube
colour's red, green and blue from COLMISSIONTORUS (255, 0, 0, the same values) where Android reads COLMISSIONTUBE's
(main's script9.cpp:569-579, FAKEMATCH #4010). Under the precompiled header, cl emits the copies in the reverse order
of their first reads, so this puts the tube's copy first, as the original's 85a32c has it. So which constant did the
original's text read?

**Try:** fit both texts' columns. The member names after `COLMISSIONTUBE.` and after `COLMISSIONTORUS.` are one
character apart, so the rows tell them apart once the case depth is right. libGTASA's script9.cpp has the tube case's
three reads at 870:25, 871:27 and 872:26 (libGTASA's lines). In this file a case body sits two tab levels below its
switch ([11-26-0033
conventions](2026-11-26-0033-where-r15c-puts-each-constructs-row-the-column-conventions-round-4-calibrated.md)). With
colfit (fm's `colk/colfit.py CTheScripts::AddScriptCheckpoint`), Android's text scores 1 of 24 rows as Android's file
has it, 17 with `--retab 4`, and 24 of 24 with the case bodies at that depth: all four tube reads from COLMISSIONTUBE.
The tagged form at the same depth scores 21 of 24, because its reads at 870-872 come out one column later (26, 28 and
27), where the torus case's own reads (882-884) sit. r4g (#4157) re-ran this, and colfit was re-run for this file on
2026-11-26.

So the original's text is Android's. With that text, cl 13 swaps the unit's `.rdata` copies at 85a32f and 85a333.
What differs is how the original's precompiled header treated specialfx.h's static consts for this unit, not the
source. pch2 found that an empty `/Yu` fixes the `.rdata` order but moves three functions, so the fix belongs to
#3750's per-unit precompiled-header question (#4153's `NO_PCH_UNITS` is the only mechanism so far). The tag stays,
and its comment now cites the columns. A form chosen only for a data order that the source doesn't explain is
evidence about the build, not about the text.
