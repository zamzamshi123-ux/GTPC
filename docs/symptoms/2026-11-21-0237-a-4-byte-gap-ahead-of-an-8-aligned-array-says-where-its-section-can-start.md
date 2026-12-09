# A 4-byte gap ahead of an 8-aligned array says where its section can start

Family: data

**Symptom:** a file's `.bss` run in the original has a few values ahead of a large array, and the question is whether
they open the same section as the array (one object file's section) or come from somewhere else. protCheck.cpp's
c8cdcc-c8cde4 holds six header constants, then 4 zero bytes at c8cde4 that nothing refers to, then `trapDisplay` at
c8cde8.

**Try:** read the gap as the array's alignment and work out where a section holding both could start (datE, #3654,
[journal](../journal/2026-11-21-0215-datE-native-id-custompipelinescommon-data.md)). A cl 13 `.bss` section with an
object of 64 bytes or more is `2**3`, and ours for protCheck.cpp is (0x118 bytes, `trapDisplay` at offset 0). c8cde8 is
8-aligned and c8cde4 isn't, so the 4 bytes are padding for `trapDisplay`. A section that also held the constants would
have to start 8-aligned, at c8cdc8 or c8cdc0, with 4 or 12 bytes of the file's own ahead of the first constant; starting
at c8cdcc, the constants can't share it with the arrays. So "the constants first, then the arrays, in one section" was
ruled out, and with it the plain reading of datC's no-PCH lead
([11-21-0057](2026-11-21-0057-protchecks-header-constants-come-out-in-the-originals-order-only-without-the-precompiled-header.md)):
either the file has more data there than the six, or the constants and the arrays are in two sections. Check each
candidate start against the alignment of the section's biggest object before matching an order.
