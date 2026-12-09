# COnscreenTimer::ProcessForDisplay inlines its helpers

The draft (44cc20, moved by SecuROM) needed `/d2inlT200` to inline `ProcessForDisplayClock` and
`ProcessForDisplayCounter`. Processing the one timer in a loop of one, as `Process` does, inlines both at the default
limits ([symptom](../decompiling.md#calls-and-inlining-calls)). Steam's VC10 code agrees with
cl 13's on what's left: both keep a pointer to the counter entry for the `CounterIndex` test beside the one to
`CounterString`, and ours has only one, which frees a register for the constant 1. Indexing the array instead of
`pTempCounter` (the test, the call or all of it) and an `Int32` loop counter didn't change it, so it stays a draft.
