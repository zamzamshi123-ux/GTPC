# A counter stepped in two blocks keeps its walking pointers apart and its count up

Family: loops

**Symptom:** the original walks two or three same-stride pointers into one array of structs, set up with `lea`s ahead
of the loop and stepped at the latch from one stride temporary (`mov eax, 5Ch; add edx, eax; add ecx, eax; add esi,
eax`), and keeps the index counting up against a limit read again from its slot (`inc ebx; mov eax, ebx; cmp eax,
[n]; jl`), where ours merges them into one pointer (displacements or `lea`s off it) and counts the trip down (`dec`).
See [11-17-1405](2026-11-17-1405-the-walking-pointer-pair-flag-is-the-latch-copys-last-use-mark.md) and
[11-17-1500](2026-11-17-1500-walking-pointers-are-marked-by-the-liveness-before-the-second-pairing.md) for the pairing
flag behind the merge.

**Try:** a `while` whose counter is stepped twice, once in a `continue` arm and once at
the end of the body, instead of once at the top or in a `for`:

```cpp
TriIdx = 0;
while (TriIdx < numTriPlants)
{
    PPTriPlant *pCurrTriPlant = &triPlants[TriIdx];
    const CVector *v1 = &pCurrTriPlant->V1; // v2, v3 likewise
    ...
    if (dist > farFadeLimit)
    {
        TriIdx++;
        continue;
    }
    ...
    TriIdx++;
}
```

On 5dad00 (CGrassRenderer::DrawTriPlants) this took the draft from 79 to 3 masked instructions: three pointers, the
original's prologue (TriIdx's 0 stored in its slot ahead of the `jle`) and its loop end, with no escaped limit. The
second step has to be the last statement of the body: moving it to before the inner loop (75) or right after the far
test (104) loses it. Not yet checked with the pairing hooks, so which part of the merge the second step defeats (the
latch copy's mark or the counter's rewrite) is open.

Also (fm-3138, [journal 11-18-2004](../journal/2026-11-18-2004-fm3138-drawtriplants-loop-forms.md)): no single-step spelling gets there (`continue`,
`goto` to the step, an inverted `if` or an `else` round the body, a guarded do-while, pointer loops: 86 to 101). Two
steps match however the loop is spelled (`for(;;)` with no step, an if/else with a step per arm), so the lever is the
second back edge with its own step.
