# Float stores after a call, each one place late, want one more pseudo-instruction ahead of the call

Folded into docs/decompiling.md#the-scheduler on 2026-11-14.

Family: order

**Symptom:** after a call that returns a float, each store of it or of what's computed from it comes one instruction
later than in the original, each behind the integer instruction the original has it ahead of, in a region far under the
82-node size. `CVehicle::AddSingleWheelParticles` (6de880), 24 bytes: `mov edx, [esi+12Ch]; fst blue` for `fst blue;
mov edx, ...`, `push edx; fst green` and `push -1.0f; fstp red` likewise.

**Try:** look at the cycle the call is issued in. The scheduler issues two nodes a cycle at most (of 11126 cycles in
hud.cpp's log none has three; the pairs are an x87 instruction with an integer one, a call or a `#615`
pseudo-instruction, and never two x87 ones). Here the log had `cycle=79 ... -> 30 33`: the `fstp vel.z` before the
call's pushes and the call itself, so the `fst` of the result waited for cycle 80, where `mov edx` (a memory read,
priority 51200 against the store's 12289) is issued ahead of it, and the other two stores follow the same way. With one
more node in the fstp's cycle the call goes to the next cycle and takes the `fst` as its pair, and everything after
is a cycle earlier against the integer instructions. A `#615` is such a node and costs no instruction: brackets round
the whole right-hand side of the statement before the call, `vel.z = (((rand() % 10000) * 0.0001f) * 0.8f + 0.0f);`,
gave the original's bytes (the brackets are FAKEMATCH #1766). Android's `+ 0.0f` there leaves no node by itself, nor
does it as `0.0f + ...` or with the zero bracketed; `* 1.0f` on the product leaves one too.
