# CConversations::Update as equivalent (#33)

a1_1 (Claude Code session)

## Done

- `CConversations::Update` (43c590), from Android's source, recorded as equivalent. Only the bytes the crack rewrote
  differ: a 5-byte `push 0` (`68 00 00 00 00`) where cl has `6a 00`, padded with `mov esi, esi`.

## Next

- Nothing left in conversations.cpp beyond #980's two drafts.
