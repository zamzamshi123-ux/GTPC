# A conversation test, the shadow camera's centre and the trees' wind (gc4)

**Done:**

- `CConversationForPed::IsPlayerInPositionForConversation` (43ac40, #33): an `else` after the distance test's
  `return false`, as in [the else symptom](../symptoms/2026-11-11-1230-an-else-after-the-first-return-keeps-its-copy-of-the-shared-return.md),
  took it from 174 bytes to 41. The rest was the last two tests: the first `PedIsReadyForConversation` as an early
  `return false` (its failure jumps back to the group test's copy) and the second's result converted with
  `test al, al; setne al`, which only `? true : false` gave (FAKEMATCH #1709; `(bool)`, `!= false`, `== true` and a
  plain return didn't).
- `CShadowCamera::SetCenter` (705590, #298): a local for `&camMatrix->pos` puts the matrix in ecx and its pos in eax,
  as the original has them (FAKEMATCH #1712).
- `CEntity::ModifyMatrixForTreeInWind` (534e90, #4): the draft's comment said only two registers differed, but the
  diff had more: PC masks `TabelEntry65536 >> 12` with `& 15` (`and ecx, 0Fh`) where Android doesn't, and with that it
  matched (with Android's `GetTimeInMilliseconds()` calls in place of the draft's `nTime`, which matched either way).
  `--accept` then refused it: Entity.csv had `?WindTabel@@3PAMA` as `unk_8ccf2c`, four bytes before the table, as the
  original reads `WindTabel[TabelEntry16]` as `[ecx*4 + 8ccf2c]` after an `inc ecx`. PC_PlantsMgr.csv already had
  `unk_8ccf30`, where the table's 16 floats are; the row is that now.

**Tried, left:** `GetTexturePoolsMemoryUsed` (730660: i and total swapped whatever the loop's form),
`CGenericGameStorage::GenericSave` (5d13e0: the ms_bFailed exit's own copy), `CGlass::CalcAlphaWithNormal` (71acf0,
looked at only).
