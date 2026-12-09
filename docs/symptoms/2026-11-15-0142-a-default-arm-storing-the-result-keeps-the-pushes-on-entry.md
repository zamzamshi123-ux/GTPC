# A switch's `default:` storing the result keeps the callee-saved pushes on entry

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** a function that is one `switch` on its argument, with a result variable set before it and returned
after, pushes `esi`/`edi` only after the switch's range test (`cmp eax, N; ja`), giving the out-of-range jump an end
of its own; the original pushes them on entry, interleaved with the result's `xor ebx, ebx`, and sends the
out-of-range jump to the shared end. Seen in `CPedAcquaintanceScanner::AddAcquaintanceEvent` (606ba0).

**Try:** `default: bAdded = false; break;` (as the first or the last label), although `bAdded` starts false. With the
draft's remaining inline difference set aside, that took it from 3 masked instructions to 0; `default: break;`,
`default: return false;` and `bool bAdded; bAdded = false;` change nothing.
