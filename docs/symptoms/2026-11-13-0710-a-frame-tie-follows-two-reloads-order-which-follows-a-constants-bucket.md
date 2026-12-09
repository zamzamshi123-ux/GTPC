# A frame tie follows the order of two reloads, which follows one constant's bucket (train.cpp's pad)

Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.

Family: locals

**Symptom:** a matching function swaps two stack slots, and one instruction moves with them, at exactly one count of
declarations ahead of it out of 64. `CTrain::AddNearbyPedAsRandomPassenger` (6f8170), which train.cpp's pad (#1204) is
for: `k` and `pool` change places (`[esp+2Ch]` and `[esp+34h]` in the pool loop), and the two reloads at the loop's
latch come out as `mov edi, k` / `mov ebx, pool` instead of `mov ebx, pool` / `mov edi, k`.

**Seen** (64 compiles of train.cpp with 0 to 63 forward declarations force-included, the frame log and the listing of
each, compared function by function):

- The tie is in the frame's list (docs/decompiling.md#the-stack-frame): `_pool$` and `_k$` are both 4 bytes with 3
  references (a store and two reloads each when the frame is packed; the listing keeps one pair). Of two with the
  same count, the one that got there first is listed first, and their last references are those reloads. So the
  slots follow the order of the reloads: `pool, k` at 63 counts, `k, pool` at one. The frame is over 128 bytes, so the slots are then sorted, with every 3-reference slot at
  the same key (750): the order in the list decides which of the tied slots each gets.
- The reloads' order follows the live ranges' numbers in the allocator's log (`node ... id=`): `_pool$` is 11 and
  `_k$` 43 at the good counts, `_k$` 11 and `_pool$` 13 at the bad one.
- Those numbers come from the order C2 let its unused constant temporaries go
  (docs/decompiling.md#symbol-numbers): the function has one whose key is a symbol number,
  `CEntitySeekPosCalculatorXYOffset::`vftable'` (`constant bucket=3 id=19 refs=0 kind=3 key=35331`), and its bucket is
  that number modulo 64. In bucket 4 it's let go between the constants 4 and 1988, and only there does `k` get the lower
  number. The other unused ones (64, 707, 4, 5, 7, 80, 50000, 88, 1000, 701) are plain numbers and don't move.
- No source form was found that breaks the tie, and none is likely: the original has the same instructions, so as
  far as its code shows `k` and `pool` had 3 references each there too, and its order was its own vtable symbol's
  number. Any of 63 counts gives it, so the pad only has to keep clear of one.
- `CTrain::CreateMissionTrain` (6f7550), the function the pad was first made for, no longer moves at any of the 64
  counts: its frame has no tie now (TrackDist 6 references, NumTrainsToBeAdded 4, the two temporaries 3 and 2, one more
  1), and the offsets #1204 names (`[esp+2Ch]`, `[esp+34h]`) are inside its pTrainsToBeAdded array now. No other
  function of train.cpp moves either (212 listings compared at each count).

**Try:** for a pad like this, sweep with the frame log and look for the constant whose bucket changes at the bad
count (compare the `constant` lines of a good and a bad log; only `refs=0` ones matter), then place the pad from its
key, without sweeping the build: here the vtable's number has to stay off 4 modulo 64. With the 38 declarations the pad
has now it's 52, so 16 more declarations in the headers train.cpp reaches would flip it; with no pad it's 14, and it
would take 54. `tools/il-dump.py` prints the number.
