# Inline copies whose bytes several names share, part 2

## Done

- 80 more unreferenced inline copies, from `4c6800` to `5ddc50`, match, tied the way
  [part 1](2026-11-11-0828-shared-byte-copies-part-1.md) says: of the compiled names with each one's bytes, the file
  after its run of copies emits only one that no earlier file emits and that isn't at another address.

## Learned

- Some asm labels name another function with the same bytes: `572ea0`, labelled
  `CSettings__SetDrawDistance`, stores to `CRenderer::ms_lodDistScale`, and Frontend.cpp's copy of
  `CRenderer::SetLodDistanceScale` has that store; `598000`, labelled `??0Iostream_init@@QAE@XZ_0`, is
  InteriorManager.cpp's `StealableInfo_t` constructor (`mov eax, ecx; ret`).

## Next

- 78 more in part 3, then the 127 with two or more names left.
