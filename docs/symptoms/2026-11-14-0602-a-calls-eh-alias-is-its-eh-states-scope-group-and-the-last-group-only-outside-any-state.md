# A call's EH alias is its EH state's scope group; the last group goes only on calls outside any state

Folded into docs/decompiling.md#exception-handlings-aliases on 2026-11-14.

Family: locals

**Symptom:** a function with exception handling has a `frame alias` line (the logging compiler, `frame-model.py show`)
whose locals aren't those of the last block with an address-taken local
(docs/symptoms/2026-11-14-0515-with-exception-handling-the-last-block-with-an-address-taken-local-decides-what-every-call-keeps-live.md).
Or it has more than one `frame alias` line.

**Try:** read which calls carry which alias. Small tests (cl 13, `/O2 /GX`, an `M` with a destructor, `V` a 12-byte
vector, `o` passed to an out-of-line `operator*`, `k` passed to `g`), with a scratch copy of the hook that also printed
each call's line:
- A call made while an object with a destructor is alive (an EH state) gets that object's scope group: its scope's
  escaping locals and those of the scopes it's inside. With `M inv;` at function scope and `{ V o; o = inv * o; ... }`
  before a loop calling `g(&k, ...)`, `Inv`, both `operator*` calls and `g` have `{k, inv}`, not o. With the same
  code inside a block `{ M inv; ... V o; ... }`, they have `{k, inv, o}`.
- The last group made in source order (solo23's head) goes on the calls outside any state, which includes the
  destructor calls at a scope's end. Above, `~M` at the end has `{o, t, k, inv}` (o's block is the last group). That
  alone keeps o live from its definition to the end: every local of the loop lists o in its `live:`. Put a block with
  an escaping local after the loop (`{ V z = L; z = *pm * z; ... }`) and `~M` has `{z, k}` instead. With `V z = L;
  out[3] = z;` (no escape) it's o's block again.
- A call with an escaping argument of its own gets that merged in, under another number: DoBulletImpact's event
  constructors, and `frame alias` lines with `calls=1`.
- StencilShadows' `sub_70fae0`: the three calls of the file's static `sub_70fa70` carry no EH alias at all. The other 10
  (the four calls before `invMatrix`, the five after it, and `~CMatrix`) all have `{vecTip, vecOrigin, invMatrix}`.
  Those are function-scope escaping locals, which every group has.

So to free a marked local, it isn't enough for a block to be last: it has to be last among the groups the calls outside
any state see. That includes the scope-end destructors, which every path reaches. In b1-style code (the destructible
object in a block of its own) that's nearly every call. With the object at function scope, it's only the calls
before it and its destructor.
