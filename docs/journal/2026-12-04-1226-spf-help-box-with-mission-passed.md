# 2026-12-04: a help box shows while a Mission Passed text does (GTA_FIXES, from SilentPatch, spF, #5007)

**Done.** SilentPatch's "text boxes can now show together with a Mission Passed text" (SilentPatch for GTA SA, MIT, by
Silent, used with his permission), rewritten as plain source under `GTA_FIXES` in `CHud::DrawHelpText` (hud.cpp).

**Cause, in our source.** `DrawHelpText` draws an ordinary help box (no stat bar) only when
`m_BigMessage[BIG_MESSAGE_COMPLETE]`, `m_BigMessage[BIG_MESSAGE_5]` and `CGarages::MessageIDString` are all empty.
Row `BIG_MESSAGE_COMPLETE` is the Mission Passed/Failed text (`DrawSuccessFailedMessage`), drawn in the middle of the
screen; the help box sits top left, so they don't overlap. The help box's state machine and its `m_HelpMessageQuick`
clock run before that test, so a help box printed together with a Mission Passed (as missions do at their end) used up
its time unseen. SilentPatch nops the jump of the first test (`58BA8F`, the 1.0 US exe's).

**The change.** Under `#if defined(GTA_FIXES)` the test leaves out row `BIG_MESSAGE_COMPLETE`; row `BIG_MESSAGE_5` and
a garage message still hide the box. The original test is in the `#else`.

**Next.** #5007's list.
