# g40: CStreaming::ConvertBufferToObject matches, DrawTriPlants unchanged

- 40c6b0 `CStreaming::ConvertBufferToObject`: 96 masked -> 0, accepted with FAKEMATCH #2832.
  - Colouring: Android's `pHasLoaded->IsFlagSet`/`AddToList` in the model arm's tail (plus Android's pHasLoaded in the
    SetAlpha flags and the IFP test, which give the same code) put pStream (86) and the byte length (82) ahead of index*20
    (72): pStream edi, the byte length ebp, index*20 ebx, as the original has them. 54 masked.
  - Round-robin: from the TXD arm's first failure on, every scratch register was one turn ahead (ecx for eax). So the model
    arm's else merged into the TXD failure, where the original merges it into the COL one. The rothook log (scratch13
    kit) put the turn between the model arm's else and the TXD arm's first RwStreamClose. The `parent`/`txd` forms,
    `rt = false` placements and `sub_409a90(index - ...)` don't move it. The parent test as its own early return with
    its own failure copy (two picks the cross-jumper then deletes, i.e. -1 turn) gives 2 masked. Tagged, as the TXD
    arm is PC-only.
  - Scheduling: the last 2 were the tail's status store sinking below the GetCdSize() load. Android's
    `pHasLoaded->SetStatus` (and `GetStatus`) gives the store its own base, and the order matches.
  - Tagged under #2832: the TXD early return, and `ms_aInfoForModel[index]` where Android has pHasLoaded in the
    four RequestModel arguments, the second arm's tail and the tail's GetCdSize. Android's pointer there makes it a
    stack variable.
- 5dad00 `CGrassRenderer::DrawTriPlants` is unchanged (79). Tried, none better: escaping triPlants (99), triPlants and
  numTriPlants (105), #2828-style re-set of pCurrTriPlant before v2/v3 (83), v1-v3 by index (83), v2/v3 declared in
  later blocks (99-106, as the const locals fold into the call), Android's `for` with the escaped limit (126). The
  requirement is unchanged: three unmerged same-stride pointers and a kept counter.
- Kit: .wt/g40/build/g40/ (rv.py: variants scored with rank-drafts, plus the colour nodes of a logging compile with
  --log; lc.sh; v40*.py, vg*.py variant files).
