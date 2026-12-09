# Four drafts matched from reading their diffs (gc3)

**Done:** four drafts in my area matched once their whole diffs were read again, rather than their comments:

- `CPlantMgr::_ProcessEntryCollisionDataSections` (5dcd80, #228): the original loads the entry's triangle count, not
  the collision data's, into the register it decrements for the calls, and tests the two conditions apart, Android's
  way; `TestSphereBox(...)` is tested as it is, not `== true`.
- `CTxdStore::Shutdown` (732000, #323): `delete ms_pTxdPool;` with no `if` round it (new symptom file).
- `CPhoneInfo::FindNearestFreePhone` (4542d0) and `GrabPhone` (454010, #46): the offset set member by member, as
  Android's FindNearestFreePhone has it, and GrabPhone's increment before a return of the sum less 1 (new symptom file).

**Improved:** `CStreaming::GetNextFileOnCd` (408e20, #10) is still a draft, but its recursion is now the original's
`jmp` back to the start: Android's `return GetNextFileOnCd(cdPosn, false);` gave a loop round the whole body, and the
result assigned and returned below gives the jmp (429 bytes off to 327). The comment says what's left.

**Learned:** a scripted pass printing each small draft's differing lines (relocated operands left out) found these in
an hour: two of them had comments that described something other than what was left.
