# A header's extra declarations flip which of two reloads comes first

Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.

Family: order

**Symptom:** a function that matched stops matching after merging `main`, though nothing it uses changed: two loads from
the stack straight after a call trade places (`mov esi, [esp + 0x34]` / `mov edi, [esp + 0x2c]` against the original's
other order), 4 bytes per block. In `cHandlingDataMgr::LoadHandlingData` (5bd830) the `!` and `$` blocks reload `this`
and their handling pointer after the first `strtok`, and two more `extern UInt16` declarations in `ModelIndices.h`, which
`Init_overlay.cpp` includes and never uses, flipped both. One more extern didn't, two did, and their names didn't matter;
five dummy externs or inline functions added in the `.cpp` itself didn't flip it back.

**Try:** a change to the function's own locals that makes no code. Dropping Android's dead initialiser, `int veh;` for
`int veh = 0;`, put both blocks back with the new header. It isn't stable: with `int veh;` the header from before the merge
flips the `$` block alone. So expect such a function to break again when a header it includes grows, and look for the same
kind of no-code change to the locals then.

The same in `CEventHandler::ComputePotentialPedCollideResponse` (4c2610, `mov ebp, [esp + 0x14]` / `mov edi, [esp + 0x34]`
at 4c27d3, #88): adding `CTaskComplexWalkRoundBuildingAttempt` and `CTaskComplexMoveBackAndJump` to `TaskCollisionResponse.h`
flipped it, either class alone didn't, the two in other headers or in another order still did, and dropping members or
virtuals from them didn't help. One more declaration anywhere did: a dummy class (only to test), or the inline
`CPedIntelligence::GetTaskPhysResponse` that `ComputeDamageResponse` needed next, which is what the branch keeps. So it's
the count of declarations, not what they are: when it flips, finish the declarations the rest of the work needs and test
again before reaching for the function's locals.

`CStats::ConstructStatLine` (55a780) flips the same way: the nine gang-kill counts it sums load in another order (`lea eax,
[edx + ecx]` against `[ecx + edx]`), whatever order the source writes them in. It, `LoadHandlingData` and
`ComputePotentialPedCollideResponse` want different counts, and an inline body counts differently from a declaration:
with #61's additions to `Camera.h` (five script helpers), `PedModelInfo.h` (`GetFlag`), `Physical.h` (`GetTurnMass`) and
three other headers, extra `CCamera` declarations fixed one at three or four more and broke another, and each merge of
`main` moved the answer. What suited all three was declaring the helpers in the headers, defining them `inline` in the
one file that emits their copies (script12.cpp), and leaving `GetTurnMass` out. So when these flip, try moving the
bodies you added out of the header, or taking one out, before adding declarations.

`conversations.h` flips `LoadHandlingData` too. It's in `Init_overlay.cpp`'s includes and Init_overlay.cpp doesn't use it. With #33's `CPedToPlayerConversations::Update`, `conversations.h` had matched with two new anonymous enums in its classes (`CConversationForPed`'s statuses and `CPedToPlayerConversations`'s `P2PSTATE_` values). Merging main's next 7 commits then flipped the `$` and `!` blocks again (`mov edi, [esp + 0x2c]` / `mov esi, [esp + 0x38]` at 5bda21). Naming the enums didn't help. Moving the `P2PSTATE_` enum out of the header, to the top of `conversations.cpp` (the only file that uses it), put both blocks back. `int veh = 0;` with both enums kept also changed the bytes, though I didn't build it to see whether they came out right, and it would be a change to someone else's function. When this flips, `try-func.py` compares against the last build, not the original. A "matches" then means the bytes are unchanged, so the variant that fixes it is the one that reports DIFFERS. Then run `build.py` to confirm.
