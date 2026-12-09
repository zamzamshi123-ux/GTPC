# 2026-11-14: CalcPedRoute's inline weights, CRope::Render's unrolled loop and an operator- one point over (inlw)

**Done.** #788 closed: `CRope::Render` (556800) matches with Android's `for (C = 0; C < 32; C++)`. The colours are the
literal 128, and Android's unused `UInt32 Alpha = 120;` is declared after `DefinedState()`, where its DWARF has it
(symptom 2026-11-14-0128). #2181 (`CPedPath::CalcPedRoute`, 453690) isn't closed. The mechanism is on the issue.
48a320 `ProcessCommands1100To1199`'s operator- is unchanged too, and the forms tried are on #67.

**Learned.**
- CalcPedRoute: PossiblyAddThisNode's `early=83` (`cost78=93`) stays the same whether it's marked `inline` or plain,
  defined before or after the caller (Android's order, all three helpers `inline`), or written with the original's
  nested ifs. Android's columns show those nested ifs (`301:6`, `303:7`/`303:25`, `305:8`: `if (!pNode->BlockedState)`
  then `if (Distance < pNode->DistanceToTarget)`). So only the call block's frequency moves the weights.
  - With Android's `for`s the eight sites sit at the floor `early * 2/3` (56/57), about 40x the frequency they'd need.
  - The search loop's form doesn't move them (55-57).
  - Nothing written after a `for` with an increment cuts the leak: a block, an empty if, a label, a call, continue,
    break or return inside the loop, pre-increment, `+= 1`, or a comma step. Neither do `/Zi`, `/Z7` or `/Zd`.
- Column arithmetic on CalcPedRoute: from the aDistList clear to the walk back the original's code is two levels deeper
  than the function's top, with no code for those two levels. The walk back's `while (pCurrentNode != pTargetNode &&
  *pNumNodesGiven < NumNodesRequested)` has its `*` at 240:42, which confirms the operand order.
- 48a320: operator- with a call as its argument scores 3 more than with a named local (14 against 11), and nothing
  about the index, brackets, the right operand or GetCoors's visibility moves it.

**Next.** #2181 needs either the two wrapping levels' meaning or a different frequency model in the original's compiler.
Helpers: /home/owner/.cache/gtasa-pc/helpers/inlw/ (runv.sh logs a variant's weights, t.sh is a scratch frequency
probe).
