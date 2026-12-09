# 2026-11-18: hd19, the ten equivalent functions against Steam (one dual)

**Done:** checked each of the ten functions recorded `equivalent` in config/matched against its Steam pair with
`dual.py --diff`.

- **Dual:** `CPathFind::FindNextNodeWandering` (451b70, Steam's 4557c0, certain), with its `CMaths::Max` written
  through a file-local ternary helper, tagged `FAKEMATCH (#3153)`. Android's text (`CMaths::Max`, an if/else in Maths.h
  as libGTASA's line table has it) leaves VC10 2 bytes off Steam: the subtraction's x and y loads before `Magnitude()`'s
  sum come the other way round (+c7). Only Steam backs the ternary, so it stays tagged; the likeliest reading is still
  the re-release's header (docs/symptoms/2026-11-14-0927). cl 13 stays equivalent. Recorded with `try-func.py --dual`,
  which regenerated config/dual-patch.csv and config/gta_sa_patched.sha256 (195 dual functions, 7764d0fe...).
- **Same logic, stays equivalent:** `CPathFind::LoadSceneForPathNodes` (44de00, Steam's 451780). Steam inlines
  `MarkRegionsForCoors` into it, and VC10 doesn't from our source (0x8d bytes against 0x1ad). VC10 gives Steam's
  out-of-line copy, 4514f0, byte for byte from our `MarkRegionsForCoors` (checked with a temporary steam.csv row), so
  the callee is the same. VC10 inlines it only with `__forceinline`, and cl 13 then inlines it too, where 1.0 calls
  44db60. `inline`, and the definition moved below the caller, leave the call under both compilers.
- **Steam's logic differs, stays equivalent** (the diffs confirmed, notes beside each function):
  - 45cea0 `DealWithNewPedPacket`: Steam tests the pool index (`test eax, eax; js`) before GetSlot's flag read.
  - 45d4b0, 45d6c0, 45dde0: the inlined `FindSizeOfPacket` returns 0x5c where 1.0 has 0x58 (`mov eax, 0x5c`).
  - 45def0 `CPlayerInfo::operator=`: Steam copies a byte at 0x146 that 1.0's class hasn't (0x326 bytes against 0x316).
  - 4600f0 `TriggerPlayback`: Steam calls 75a5f0 after 74e180, a call 1.0 doesn't have.
- **No Steam pair, stays equivalent:** 52f590 `SetMouseButtonAssociatedWithAction` (the only candidate, 53d870, has no
  callers and the class's members 8 bytes on: it tests +0xb78 to +0xb90 where 1.0 tests +0xb70 to +0xb88) and 531f20
  `ReinitControls` (Steam's counterparts of its callers don't call it).

**Learned:** VC10's inliner from our pathfind.cpp won't take `MarkRegionsForCoors` into `LoadSceneForPathNodes` even
with `inline`, so Steam's inlining is either a source change in the re-release or a context our file doesn't have; no
form found that VC10 inlines and cl 13 doesn't.

**Next:** #3153, a natural form for 451b70's Max, or evidence for 1.0's header. The others need nothing more unless
the Steam map changes.
