# A copy's source used after the copy keeps the two in separate registers

Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.

Family: locals

**Symptom:** a loop that ends `a = b; arr[n++] = b;` and starts again reading `a`. The original has `a` and `b` in one
register: before the loop `a` is loaded into ebp, in the loop `b` is ebp, and the loop's end only stores it to `a`'s
slot (`mov [esp+20h], ebp`). Ours has `a` in esi before the loop and copies it at the end (`mov esi, ebp` ... `mov
[esp+20h], esi`), and the rest of the function follows (1045 bytes in `CCarCtrl::GenerateCarCreationCoors2`, 424210).
The allocator's log has `a`'s piece wanting the other's register and not getting it: `node _CurrentNode$ prio=82 ...
free: esi edi ebx prefer: ebp:2`, `pick ... -> esi`, ebp being `_NewNode$`'s.

**Try:** put the source's last use ahead of the copy: `arr[n++] = b; a = b;`. With `b` dead at the copy the two don't
interfere, the copy's preference is granted and it leaves no instruction. It matched with that alone (FAKEMATCH #2129,
as Android has the copy first). Using the copy afterwards instead (`a = b; arr[n++] = a;`) changes nothing: cl puts `b`
back. So when a `prefer:` line names a register the range didn't get, look for a use of the copy's other side after
the copy.
