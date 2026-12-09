# 2026-11-07: conversations.cpp drafts

**Done:** `CConversationForPed::IsPlayerInPositionForConversation` (`43ac40`) and `CConversationForPed::Update`
(`43c190`, #33) are drafts. `CPed` has `pLastDamageEntity` (`0x764`) and `LastDamagedTime` (`0x768`), and
`CConversationForPed` has Android's status enum.

**Learned:** what PC's code changes from Android's, each seen in the asm:
- `IsPlayerInPositionForConversation` tests `bRandomConversation` without `== true` and the group size with `>= 1`.
- `Update` drops `== true` on `IsPlayerInPositionForConversation` and `ConversationYesJustDown`, tests the status as
  `PED_SPEAKING || WAITINGFORINPUT || INACTIVE`, and reads the pad before the node index.

With these, `Update` has the original's calls in its order and is 4 bytes short. The rest is where `edi` is saved, a
store copied into each arm, and padding in the inlined `strcpy`. `IsPlayerInPositionForConversation` differs in where
its shared `return false` goes and in a `setne` on the last call's result.

**Decided:** `CConversations::Update` (`43c590`) was left: it has a 5-byte `push 0` and a `mov esi, esi`, which
decompiling.md lists as bytes rewritten after compiling, and its `CAudio__` labels would need renaming. 

**Next:** `CPedToPlayerConversations::Update`, and these two drafts.
