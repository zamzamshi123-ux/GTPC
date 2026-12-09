# A register parameter's home slot is live through the loop that holds its first IL reference

Family: locals

**Symptom:** a loop head rewritten to give one top test (a real flag, a different first test) grows the frame by a
slot, `sub esp, 50h` against the original's `4ch`, and the slot that stopped being shared is a register parameter's
home. In CReplay::PlayBackThisFrameInterpolation (45f380, #2781) pAddress is kept in ebx, and its home `[esp+6ch]` is
shared by VehicleRef, a temporary, pVehicle and the placement-new `$T`s. The frame log's `frame var _pAddress$ ...
live:` line lists only the other parameters in the original's form, and every variable in the grown one.

**Try:** look for the parameter's first IL reference moving into the loop, and give it one before the loop. cfb
(2026-11-25, #4129; `~/.cache/gtasa-pc/fm/cfb/kit/m2.cpp` to `m6.cpp`, a placement-new loop under `/GX` that
reproduces 45f380's sharing and its dead `mov ebp, [pVehicle]`) found:

- The slot is shared with `p == p && ...`, `p->off >= 0 && ...` (an unsigned offset), `p->buf == p->buf && ...`, the
  plain rotated loop (its guard reads p), and a front-end-folded first test.
- The slot is its own (+4) with `!bFinished && ...` (dead or used), `t == t && ...` on another parameter,
  `pk0 == pk0 && ...` on a local, `nState == 0`, `bLoop`, or a pointer flag.
- It's shared again with the same flag heads plus any read of p before the loop: `A *pA = p;`, `int nOff = p->off;`,
  `uint8 *pk0 = p->buf;`, even unused.

Once rotation's guard copy of the head is folded away, p's first IL reference is the loop's real test, inside the
loop, so its home is live round the whole loop. A head whose folded test reads through p leaves a reference in the
guard, outside the loop, and the home dies there. In 45f380 the used-flag head is `sub esp, 50h`, and with
`uint8 *pPacket = &pAddress->field_4[pAddress->field_0];` before the loop it's `4ch` again. This is why the
self-comparison `pAddress == pAddress` (replay.cpp:2119's first part) gives one top test without moving the frame
([11-16-0327](2026-11-16-0327-a-self-comparison-as-the-first-loop-test-leaves-one-top-test-without-a-frame-slot.md)).
It's still steering, so it stays tagged: the used flag with the pre-read gets the frame right, but it changes the
loop's exits and with them an inline verdict
([11-25-1407](2026-11-25-1407-a-loops-exit-flow-is-split-evenly-over-its-exits-so-a-return-in-the-body-makes-it-hotter-than-a-flag-and-break.md)).
