# The layout pass's `copy` also applies to a small join inside a function, and a store of an immediate can be the one too many

Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.

Family: flow

**Symptom:** an if/else-if chain's arms each end in a copy of the two or three instructions that follow the chain
(`fld [var]`, a store of zero, `jmp`), where the draft has those once, after the chain, and each arm jumps to them.
The arms' copies also each have their own `xor ecx, ecx`. `CCam::Process_FollowPed_SA` (522d40, a draft), the mouse's
alpha arm: `AlphaSpeed = 0.0f; Alpha += StickAlphaOffset;` after the five fade arms. Writing the statements in each
arm isn't it: then the arm's value is added straight in (`fadd [0.05]`) and never stored and loaded.

**Try:** look for the `copy` lines of the join's label in the block log; they aren't only for blocks that end the
function. Here `blocks ... copy L103107@13477 for jmp@13467 cost=21 limit=20 call=0 -> kept`, once per arm: the join
is one over the limit. Its instructions are the original's but for the store, `mov [AlphaSpeed], 0` and `xor edx,
edx` after it where the original has `xor ecx, ecx` and `mov [AlphaSpeed], ecx`. So the copies look like a
consequence of where the constant 0's register is live (`node class=0 id=12 tv0 prio=2 ... free: edx` in the
allocator's log: in the draft the zero is in edx from the BetaSpeed blend on, across `ClipBeta`, whose `this` keeps
ecx from it), not a second difference; that the register form of the store costs one less is inferred from the two
listings, not read in C2. **Not solved** in 522d40: the original's zero is in ecx from the join on and the five uses
ahead of it are immediates; making any one of those five non-zero as a probe leaves the range in edx.
