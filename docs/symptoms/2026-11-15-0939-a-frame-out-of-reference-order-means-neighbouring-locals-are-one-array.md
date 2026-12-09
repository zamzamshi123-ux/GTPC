# A frame out of reference order means neighbouring locals are one array

Folded into docs/decompiling.md#the-stack-frame on 2026-11-15.

Family: locals

**Symptom:** the frame is the wrong size, and when you read the original's frame slot by slot (`frame-model.py original`
on a realigned diff, adding up each slot's references), the keys aren't in order. Past 128 bytes, C2 sorts the slots by
references * 1000 / size with a quicksort (1079d2c0), so the keys always run down from the lowest slot. In
`sub_70fae0` (70fae0) the triangle loop's vecA, vecB and vecC sat at -240/-228/-216, with 1416, 1333 and 500, after
slots of 1000. The edge loop's vec1 and vec2 sat at -240/-228 as well, and nothing ever touched -204.

**Try:** make the locals at consecutive offsets one object, so that their references count against one larger size. In
70fae0 the three points became `CVector vecIn[3]`, the world points `vecWorld[3]`, and the edge's points a 48-byte
`CVector vec[4]` with only two entries used: 38 references over 48 bytes is 791, which falls between the 1000s and
vecWorld's 750. A 24-byte array would join a 12-byte `$T`'s slot first, as the list runs by size, and a 36-byte one
would sort ahead of the 1000s. That made the frame 0x148, the original's size. Together with the next symptom and four
other forms, sub_70fae0 and someShittyCrash_afterCarBlownUp (710310) matched. The 4-element array is FAKEMATCH #2611.
