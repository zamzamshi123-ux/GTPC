# How a fixed array's element pointer shows which sites went through it

Family: locals

**Symptom:** an element of a global array (`gArr[i]`, a static member array such as `m_aComboData`) is read or written
at several places, with calls between them, and you can't tell from the rows whether the source spelled
`E *p = &gArr[i]; p->m` or `gArr[i].m` at each place. cl 13 compiles it in one of three ways (`/O2`, a 16-byte element,
two calls between three reads; test file in the journal entry of the same time):

- `shl esi, 4; add esi, OFFSET gArr` then every access as `[esi + k]`: the pointer at EVERY site.
- the first access(es) as `gArr[esi + k]`, then `lea esi, gArr[esi]` and the rest as `[esi + k]`: by index at the
  first site(s), then the pointer for every later one.
- every access as `gArr[esi + k]`, with only `i * 16` kept: all by index, OR the pointer at some sites with a by-index
  site after a pointer site. A single by-index read or store after the pointer's first use folds the pointer away
  completely (the same bytes as all by index), even when the pointer is live across both calls.

The `[esi + k]` forms also change the first read of a float copied to a local: through the pointer it's an integer copy
(`mov eax, [esi]; mov [x], eax`), by index (when the base is a pointer member, `s->arr[i]`) it was `fld`/`fstp`.

**Try:** read the array's first access in the original. `add reg, OFFSET arr` right after the scaling means Android's
pointer at every site, as `CTaskSimpleFight::ProcessPed` (629920, `imul edi, 088h; add edi, offset m_aComboData`) and
`CVehicleModelInfo::PreprocessHierarchy` (4c8e60, `lea ebx, [ebx*4 + ms_vehicleDescs]` then `[ebx]`) show; there's no
site mix to try. Only the third form leaves the mix open, and there the mix shows only through register priorities
and scheduler edges (#2836's 40c6b0). When the base is a member read through a pointer, a by-index site reloads the
base after each call (the slot sweep's rule holds: `mov ecx, [edi+4]` again after `call g`).
