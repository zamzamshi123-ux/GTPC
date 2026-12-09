# Each branch's own `return false` orders its last call's `mov ecx` and merges the right tails

Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-14.

Family: flow

**Symptom:** an if / else-if chain whose branches each end in `if (...) { ...; g.Call(a, b); g.Call(b, a); return true; }`
and fall through to one `return false` at the function's end. Two of the branches' last calls load the object after the
last push (`push esi; mov ecx, offset AudioEngine; call`) where the original has `mov ecx, offset AudioEngine; push esi;
call` (`CPhysical::ApplyCollision(CPhysical *)`, 548680), or two branches each keep their own copy of the call pair where
the original's later branch jumps into the earlier one's (`ApplySoftCollision(CPhysical *)`, 54a2c0, 0x62 bytes longer).
The scheduler log has the push and the `mov ecx` at the same priority, the push first in the block.

**Try:** give each of those branches its own `return false;` after its inner `if`, leaving the function's last
`return false` for the last branch only. Both differences went with that (the ped-ped branch already had one in both,
which Android's doesn't; in 54a2c0 one branch alone did nothing or made it worse, both together did it; in 548680 one
in the last branch as well changes nothing). It's 2026-11-12-2235's rule from the other side: there an arm's own
`return` put the push first.
