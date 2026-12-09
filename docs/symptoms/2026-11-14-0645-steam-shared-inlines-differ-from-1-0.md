# Steam's re-release changed some shared inlines and tables, not just functions

Folded into docs/decompiling.md#dual-matches on 2026-11-14.

Family: tools

**Symptom:** a rewritten function that cl 13 gives as `equivalent` differs on VC10's side from its `certain` Steam
pair only inside an inline every caller shares, with a value or a test that 1.0's bytes have nowhere:

- `CReplay::StreamAllNecessaryCarsAndPeds` (45d4b0, Steam's 461a70), `FindFirstFocusCoordinate` (45d6c0, 461eb0) and
  `IsThisPedUsedInRecording` (45dde0, 462670) inline `FindSizeOfPacket` (45c850). Steam's copy returns 0x5c where 1.0
  returns 0x58 (the only 0x58 case is type 5), and its size blocks come in another order (4, 0x34, 0x38, 0x3c, 0x4c, 8,
  0x5c, ...), where VC10 puts them in our source's case order (4, 0x38, 0x3c, 0x4c, 0x34, 0x58, 8, ...). Everything
  else in the three is VC10's byte for byte.
- `CReplay::DealWithNewPedPacket` (45cea0, Steam's 461500) has `test eax, eax; js` on the pool index before
  `GetSlot`'s flag read: Steam's pool getter tests for a negative index, 1.0's doesn't.

**Try:** nothing on these: their 1.0 source can't give Steam's bytes, so they stay `equivalent`. When a VC10 diff is
inside an inline, check the other Steam callers of that inline first: if they all have the same change, it's the
rebuild's header, not the function. A Steam caller of `FindSizeOfPacket` or of the pool getters can't be dual with
1.0's inline. Related: [2026-11-12-1223](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) for whole
functions.
