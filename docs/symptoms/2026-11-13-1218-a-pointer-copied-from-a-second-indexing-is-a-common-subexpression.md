# A pointer copied from a second indexing is a common subexpression

Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-14.

Family: order

**Symptom:** `p = &arr[i];` where the original works out `i * size` in a scratch register, then loads the array's base
and adds the two with an `lea` into p's register. Ours loads the base first and builds the address in p's register.

**Try:** index `arr[i]` a second time before the first call (`arr[i].loading = true;` where Android writes
`p->loading`), as CdStreamThread (406560) does. The commute log shows why: the address becomes one of C2's temporaries
(`tv198`), shared by both uses, and p is copied from it. Either the next statement or the test after it can hold the
second indexing; both give the same code.
