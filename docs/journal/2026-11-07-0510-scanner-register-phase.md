# 2026-11-07: why FinishedPlayingScannerDialogue's registers follow the headers

**Done:** #693. The function isn't one of the rewritten ones, as `deps/game/gta_sa.exe` has no `jmp` in it. It stops depending on
the headers with `AudioEngine` declared on the file's first line, which is a FAKEMATCH (#802).

**Learned:** scanning `struct Dn;` lines added to the preprocessed file gives a period of exactly 64 and a window of 15, which
only follows the lines ahead of AudioEngine's declaration, and whose start moves with the constant of the call that uses it.
[The symptom](../decompiling.md#registers-locals-and-the-stack-frame-locals) has the numbers. Why the
order of those two swaps the two loads later on is still unknown, as nothing traces the register allocator.

**Decided:** no form of the function was looked for beyond that: the window depends on the symbol's number and a constant the
original fixes, so the number has to be pinned instead. Pinning it at the top holds for all 64 values at both positions tried.

**Next:** a `CVector::Set` needs no stand-in on this file's account now.
