# CConversations' small functions

16 functions match (#33), with `CConversationNode::Clear`, `ClearRecursively` and `CConversationForPed::Clear` taken from #32's list, as they're this file's first functions: see the
symptom on callees in the same file. `CPed::PedIsInvolvedInConversation` returns `Bool8`.

Drafts: `CConversations::Clear` and `IsPlayerInPositionForConversation` look rewritten after compiling, with short padding, junk after the `ret` in the first and 3 nops
in the second. `PedIsReadyForConversation` has a near `jne` where a short one reaches, as `SkipCanBeActivated` does in #41. `DoneSettingUpConversation` differs in two moves near its end,
and `IsConversationAtNode` in where the `return false` goes.

Left in asm: `CConversations::Update`, which has a 5-byte `push 0` from a rewrite; `CConversationForPed::Update`, `CConversationForPed::IsPlayerInPositionForConversation` and
`CPedToPlayerConversations::Update`, not tried; and `sub_43C600` to `sub_43CE60`, maths and empty functions that nothing here says the owner of.
