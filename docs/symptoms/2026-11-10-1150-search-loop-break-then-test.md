# A search loop unrolled with `add eax, N` stubs is a `break` and a test after the loop

Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-15.

Family: loops

**Symptom:** a 16-entry search loop that the original unrolls by 8, with a block per copy after it (`inc eax`,
`add eax, 2` ... `add eax, 7`, each `jmp` to one `cmp eax, 10h` / `jge`), where ours, returning or acting inside the loop,
isn't unrolled at all. Four `CVehicleRecording` functions had it (`IsPlaybackGoingOnForCar`, `SetPlaybackSpeed`,
`StopPlaybackRecordedCar`, 4594c0, 459660, 45a280).

**Try:** `break` out of the loop and test the index after it, as `IsPlaybackPausedForCar` in the same file already did:

```cpp
Int32 C;
for (C = 0; C < 16; C++)
    if (bPlaybackGoingOn[C] && pVehicleForPlayback[C] == pCar)
        break;
if (C < 16)
    PlaybackSpeed[C] = Speed;
```

The stubs rebuild `C` for the copy that found it, and the `cmp eax, 10h` is the `if`. VC10 unrolls the same source by 4,
which is what Steam's `IsPlaybackGoingOnForCar` has.
