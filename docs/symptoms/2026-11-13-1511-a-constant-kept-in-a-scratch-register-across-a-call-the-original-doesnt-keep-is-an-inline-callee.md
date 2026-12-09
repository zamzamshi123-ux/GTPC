# A constant kept in a scratch register across a call, where the original has immediates: the callee is `inline`

Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.

Family: calls

**Symptom:** a draft is the original instruction for instruction except for registers around one stretch: ours loads
a constant 0 into `edx` early (`xor edx, edx`) and uses it for every zero store and compare from there on (`mov [edi +
0C0h], edx`, `cmp word ptr [eax + 10Eh], dx`), across a call to a small function of the same file, where the original
stores immediates and only zeroes a register (`ecx`) after the call, in the last arms. The scratch registers picked for
reloads rotate differently after it, and a join the layout pass would copy into each arm costs one more (`copy ...
cost=21 limit=20 -> kept`), so the diff looks like several things. `CCam::Process_FollowPed_SA` (522d40): 1255 bytes,
28 hunks, all of it one constant's live range reaching across `ClipBeta()`.

**Try:** cl knows which registers a function it has already compiled leaves alone (docs/decompiling.md, the
`CConversations::RemoveConversationForPed` row), and keeps a value in `ecx` or `edx` across a call to it. The other way
round is evidence too: if the original keeps nothing in a scratch register across a call to a function that plainly
leaves them alone (ClipBeta is two compares and uses only `eax`), cl didn't have the callee's registers when it
compiled the caller. Probe by taking the callee's body out of the file (`#if 0` round it, try-func on the caller only):
here the caller then matched. The natural form that does the same is `inline` on the callee's definition, which is
what Android's source has (`inline void CCam::ClipBeta()`): the call stays a call, the function is still emitted in
its place in the file, and its callers are compiled knowing nothing of its registers. The build matches with it, so no
other caller in Camera.cpp held a scratch register across that call. So when a small callee of the same file is called
and not inlined, check Android's definition for `inline` before anything else. To find which of several earlier uses
belong to the range, make them non-zero as a probe a group at a time (here the three ahead of the call: with those at
1.0 the rest of the function was the original's).
