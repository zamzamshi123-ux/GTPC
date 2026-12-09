# 2026-11-11: CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTasks matches with a pad

**Done.**

- PedGroup.cpp (#56): `CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTasks` (5f8180) matches, and with it the
  out-of-line `CTaskComplexSequence::Clone` (5f6710) that only it calls. Its last difference, a pair of reloads, follows
  the number of symbols declared ahead of `CTaskComplexSequence`'s constructor, mod 64, in a window of one value; 30
  `struct` forward declarations ahead of PedGroup.cpp's includes give it (FAKEMATCH #1602).

**Learned.**

- None of the drafts' header declarations belongs outside `NONMATCHING` for it: eight of their nine blocks are each
  needed, as they only add up to the count ([symptom](../symptoms/2026-11-11-0301-a-called-constructors-symbol-number-sets-a-reload-order.md)).
- A `/FI` forced include counts one more than the same lines in the file; `struct` forward declarations do count.
- Compiling one file with `CL.EXE` directly and comparing one COMDAT section, 8 at a time, makes a 64-value sweep a
  couple of minutes.

**Decided.** A pad, like train.cpp's, as the original's include list can't be recovered; the maintainer re-tunes it when a
header change flips it.

**Next.** Large named functions still in asm.
