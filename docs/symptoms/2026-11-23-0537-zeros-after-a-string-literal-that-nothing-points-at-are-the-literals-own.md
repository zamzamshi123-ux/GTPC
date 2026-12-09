# Zeros after a string literal that nothing points at are the literal's own

Family: data

**Symptom:** LINK's `.rdata` comes out 4 early after a string of one object (lnk4's 859c5c: 4 zeros between
replay.cpp's `"GtaSA29"` and `"replay.rep"`), no input has the bytes, and nothing in the original points into them.
cl gives a string literal COMDAT its length and alignment 4 (`""` alone gets 1), LINK packs the COMDATs, and ld's row
for the string had covered the zeros with its size (12 for an 8-byte string).

**Try:** make the literal as long as its row: `"GtaSA29\0"` (9 bytes, `??_C@_08DIMPLIDB@GtaSA29?$AA?$AA@`) in both of
replay.cpp's uses, which push one address, and rename the row and alias. 9 to 12 bytes give the same image. The bytes
of the build are the same, and LINK's `.rdata` runs on to the next drift (859f2c, asm/'s data).
