# A called constructor's symbol number sets a reload order, in a window one value wide

Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.

Family: locals

**Symptom:** two reloads come out in the other order and nothing in the function moves them, but switching on unrelated
header declarations does: `CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTasks` (5f8180, #56), as in
[the drafts' header declarations](../decompiling.md#registers-locals-and-the-stack-frame-locals). It
builds an array of `CTaskComplexSequence`, so `__vector_constructor` gets the constructor's address, `0x40` and 8.

**Seen:** compiling PedGroup.cpp straight with `CL.EXE` and comparing just that function's COMDAT bytes (8 compiles at a
time, a few seconds each, where `try-func.py` takes 13 seconds a try):

- N declarations at the top of the file, ahead of the includes, match at N = 30 and at no other N of 0 to 63. The
  same lines in a `/FI` forced include match at 29 and 93: the included file counts one itself.
- `struct D;`, `extern int`, `void f();` each count one, and `enum E { e0, ..., e27 };` counts 29, the tag and its
  enumerators. So the earlier finding that struct pads "changed nothing" only covered counts that missed the one value.
- On the `/EP` output, with 19 lines at the top (20 matches there, as the macros are gone), one more declaration
  inserted anywhere up to `CTaskComplexSequence();` in TaskBasic.h's class makes it match, and anywhere after it (the
  class's later members, the rest of the file, ahead of the function) doesn't. So it's that constructor's number.
- With the drafts' header blocks on, any one of the nine blocks left out stops it, except PedIntelligence.h's `friend`:
  they only add up to the count.

**Try:** when a function's registers or reloads follow unrelated header changes, list what it takes the address of or
calls with constants (a constructor passed to `__vector_constructor` here, a global loaded with a constant in #693), and
sweep 64 pad counts at the top of the file; bisect where one more line stops counting on the preprocessed file. Here it
became a pad of 30 `struct` declarations ahead of PedGroup.cpp's includes (FAKEMATCH #1602), as with train.cpp's #1204.
