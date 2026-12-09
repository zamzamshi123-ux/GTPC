# A plain local goes below two locals an `__asm` block stores to, so the original's order needs them in one object

Family: locals

**Symptom:** a function with `__asm` blocks that `lea` the address of a local and store through it (SecuROM's label
markers in osw.cpp's `sub_746800`, 746800). The original has the two locals the blocks store to at `[ebp-0Ch]` and
`[ebp-8]`, and an ordinary local (a call's result, never read) at `[ebp-4]`. With three separate 4-byte locals cl 13
always puts the ordinary one lowest (`[ebp-0Ch]`) and the other two above it in their original order (`-8`, `-4`).

**Try:** make the two stored-to locals one 8-byte object (the matches below); no order or form of three separate
locals tried gets there.

**Tried** (#2869), each with the blocks and the call unchanged, through `tools/try-func.py --frame --diff`; all but the
last three differ only in those offsets:

- `UInt32 *start = NULL, *end = NULL;` with `UInt32 sum = sub_7467D0(start, end);` declared at its use.
- `UInt32 sum = 0;` up front (cl drops the dead store; same frame) and `sum = 0;` written just before the call (the store
  stays, an extra `mov [ebp-0Ch], 0`; same frame).
- `volatile UInt32 sum`; `start`/`end` as `UInt32` cast at the call; `start = end = NULL;`.
- `(void)sum;` after the call, the call in a block of its own, `if ((sum = sub_7467D0(...)) != 0) {}`.
- The result discarded: the store to `[ebp-4]` goes, so it's a variable of its own in the original.
- asm28's 12 orders of declaration and initialisation (#2869's body).

**Matches:** any form that makes the two stored-to locals one 8-byte object: `UInt32 *range[2]` (with `lea ebx, range`
/ `range[4]` or `range + 4` in the blocks), `struct { UInt32 *start; UInt32 *end; } range;`, and a 12-byte
`struct { UInt32 *start; UInt32 *end; UInt32 sum; }` that holds the result as well. Nothing tells these apart, so the
source keeps the array under its FAKEMATCH.

**Not explained:** why the 8-byte object goes below the 4-byte local when the frame list is sorted smallest first
(docs/decompiling.md#the-stack-frame). The `frame` lines of `tools/logging-cl.py` would show it; they weren't logged.

**Update (fsf, 2026-11-27):** the array is no longer a FAKEMATCH: the maintainer accepted it as one of equal forms on
#3296 (2026-11-20, class T), and sub_746800 is now `CheckCodeSum` (src/Game/win/osw.cpp, was FAKEMATCH #2869).
