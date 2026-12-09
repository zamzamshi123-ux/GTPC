# Two conversations.cpp drafts are dual

`CConversations::IsConversationAtNode` (`43b000`) and `CConversationForPed::Update` (`43c190`), both moved by SecuROM, now
give the compact exe's bytes but for SecuROM's (cl 13) and Steam's (VC10).

- IsConversationAtNode: one `if` per failing test, as in
  [2026-11-09-1914](../decompiling.md#conditions-switches-and-branch-layout-flow). The combined
  condition, written either way round, left the `return false` block after everything; with two `if`s both compilers put
  it before the inlined FindConversationForPed's found-pointer block.
- Update: Steam's code showed the shape. Its speaking branch stores only `m_LastChange` and then falls into the else's
  `m_LastTimeWeWereCloseEnough = CTimer::GetTimeInMilliseconds()`, so that store is one statement after the `if`/`else`,
  where Android has it in each arm. That also made cl 13 save edi before the first timer test, as the original does.
  `dual.py --diff` printed `not dual` with no differing line for this one, where the plain run says `dual`.

Next in this area: `COnscreenTimer::ProcessForDisplay` (44cc20) and `AddToListOfConnectedLodObjects` (470980).
