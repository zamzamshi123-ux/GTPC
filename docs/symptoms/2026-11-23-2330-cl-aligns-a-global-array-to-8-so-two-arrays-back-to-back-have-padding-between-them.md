# cl aligns a global array to 8, so two arrays back to back have padding between them and their section is 8-aligned

Family: data

**Symptom:** a file's `.data` starts 4 bytes past the end of the object before it (PedFight.cpp's at 8d21f8, after
Ped.cpp's 8d21f4), or two tables of the same type sit back to back with no gap where one starts 4 bytes off an
8-aligned address (PedFight.cpp's anim ids at 8d2218 and 8d225c).

**Try:** cl 13 gives a global array 8-byte alignment (`float a[5]; float b; int c[17]; int d[17];` puts 4 bytes ahead
of `d` and makes the section 8-aligned), a scalar its own size. So a run that starts 8-aligned after a 4-byte gap
begins with an array, and two tables with no gap between them where one would be padded are one array: PedFight.cpp's
`gaUnusedFightFloats[5]` and `gaUnusedFightAnims[2][17]` give its 0xa8 bytes at 8d21f8 (dat, #3736).
