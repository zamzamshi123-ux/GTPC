# CEntity::RegisterReference and three near misses (gc7)

## Done

- `CEntity::RegisterReference` (571b70, #178) matches with `pNewRef = CReferences::pEmptyList; if (pNewRef) { ... }` at
  the end, where Android tests the list and copies it inside the block (FAKEMATCH #1807). With Android's order cl pushes
  ebx, esi and edi ahead of the `jne` for a list that isn't empty, so that path lands inside the saved region; with the
  copy first, the pushes come after the `jne` and the pops before the last test, as in the original.
- `copyAtomicGeometry` (5dd100, #228) is 29 bytes off, from 57: the counts read in the other order (vertices first) and
  the old geometry's texture coordinates before the new one's. What's left is which triangle array is walked.

## Learned

- Which of two arrays a copy loop walks follows something other than the order of the two locals' declarations, the
  order the loop uses them in, or the valued-locals count: none of those moved `copyAtomicGeometry`'s triangles, though
  the declaration order did move its texture coordinates' copy.

## Left

- `CCarEnterExit::IsClearToDriveAway` (6509b0) and `CRadar::DisplayThisBlip` (583b40): unchanged, with what was tried
  added to their comments.
