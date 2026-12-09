# 2026-11-15: how cl 13 picks loop counters and walking pointers (ivsr)

**Question.** How does cl 13's loop optimiser choose induction variables and strength-reduce: counter or pointer, up or
down, how many pointers, how an index is scaled, and the order of the steps at the latch. Then apply it to the drafts
whose gap is a loop's induction shape: `CProjectileInfo::Update` (738b20), `CSkidmarks::Render` (720640) and
`CGrassRenderer::DrawTriPlants` (5dad00).

**Rule.** In docs/symptoms/2026-11-15-2041-cl-13-loop-optimiser-counters-pointers-and-the-100-block-limit.md. In short:
a loop over 100 blocks (C2's `-Loop#` default) is not loop-optimised at all; otherwise each element size that isn't 1,
2, 4 or 8 gets one walking pointer per counter, the counter survives only when it's still needed or the limit may
change, and the latch steps the counter first and then the pointers in an order that the statements don't decide.
Where it lives in C2 (the `-Loop#` check, the pairing of candidates, the new induction temporaries) is in
`/home/owner/.cache/gtasa-pc/ida/ivsr/NOTES.md`.

**Experiments.** Eleven tiny files with the logging compiler (on the branch's `build/iv/`, not committed):

| case | predicted | got |
|---|---|---|
| two `int` arrays, counter unused | one pointer, the other as a difference; count down | `sub ecx, eax`, `[ecx+eax]`, `dec edx` |
| counter passed to a call | counter kept, `[base + i*4]`, no pointer | `inc esi; cmp esi, edi`, `[ebx+esi*4]` |
| limit is a global | counter kept, limit re-read | `mov eax, gN; inc esi; cmp esi, eax` |
| three fields of one 0x5c element (pointer local, direct `&t[k].f`, or locals) | one pointer, two `lea`s | the same for all |
| parameter limit whose address is taken | counter kept, limit re-read from its slot | `inc eax; cmp eax, [n]` |
| elements of 12, 72 and 4 bytes, uses in 12 orders | three groups; step order independent of uses | the same steps in all 12 |
| 36-byte element in a loop of ~62 blocks vs ~122 | pointer and end compare vs none | `cmp esi, gP+1152` vs `lea r,[i+i*8]`, `[r*4+gP+16]` |

**Drafts.** None matched; each comment now records the exact requirement.

- 738b20: the loop is over the limit in the original too, so the top's shape is not strength reduction. Android's
  `pProjInfo->m_bProjectileActive` gives the original's `i * 9` scaled by 4 in both addresses with i in eax, but the
  pointer then gets no stack slot (15 -> 211 masked); the original stores it to `[esp+30h]` at its definition.
- 720640: the second vertex written from the first (`vert + 1`) gives the original's step order, but the loop is then
  unrolled four times. Android's `m_3d[Point * 2 + 1]` (and two other spellings) stays at 5 bytes.
- 5dad00: the original keeps TriIdx and three separate same-stride pointers. No tested form gets either without
  something Android's text doesn't have (a value use of TriIdx, a limit that may change, or hand-stepped pointers).

**Next.** A hook on `loop_strength_reduce_pair_ivs` (10742b27) that prints each candidate pair and why it was refused
would show the key for the latch order and what kept DrawTriPlants' three pointers apart.
