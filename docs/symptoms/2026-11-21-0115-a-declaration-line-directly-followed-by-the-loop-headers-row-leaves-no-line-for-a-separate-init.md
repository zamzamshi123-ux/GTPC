# A declaration line directly followed by the loop header's row leaves no line for a separate init

Family: locals

**Symptom:** a loop counter is declared bare and set by its own statement (`T x; ... x = 0; ... while (x < n)`), and
libGTASA's DWARF puts the last declaration before the loop on the line right before the header's row, so the init
statement that ours has between them has no line to be on.

**Try:** move the init to a line the DWARF leaves free, or into the declaration or the header. aud10 (#3634) found
`CVehicleRecording::SetRecordingToPointClosestToCoors` (record.cpp) with `IndexInRecording` at 431, `NearestDist` at
433 and the `while` header's row at 434: ours had `IndexInRecording = 0;` after NearestDist's line, with no line for
it there. Line 432, between the two declarations, is free, and that's where it went, with the same bytes:

```cpp
    Int32 IndexInRecording;
    IndexInRecording = 0;
    float NearestDist = 999999.9f;
    while (IndexInRecording < PlaybackBufferSize[C])
```

`CTrain::RemoveAllTrains` (train.cpp) is the other side of it: `pVeh` at 2478, then `i` at 2480 with VehiclePool's
inlined `GetSize` record on 2480 itself, so `i`'s init is on its declaration line (`Int32 i = VehiclePool.GetSize();`,
lds5 #3637, 164 of 164 bytes in the r15c splice), and `CTrain *pTrain = (CTrain *)pVeh;` is one line (DWARF 2489,
the `while` at 2490; aud10).
