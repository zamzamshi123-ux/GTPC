# 2026-11-19: fm5, the Game/Task FAKEMATCH issues: SeekEntityAiming's early-outs (#3423), location lists for #3418 and #983

**Done:** a pass over the 13 open FAKEMATCH cleanup issues whose tags are all in src/Game/Task. One issue's tags go
(#3423) with no change to the compact exe's bytes:

- **#3423** (`CTaskComplexSeekEntityAiming::CreateNextSubTask` 695c20). Each case now leaves early when there's no
  target, with `if (m_pTargetEntity == NULL) { pNextSubTask = NULL; break; }`, then builds its task at the case's own depth.
  - **Where the `new` goes.** libGTASA's `new` is at 728:18 and 738:18. That's `pNextSubTask = new` two tabs in, the
    same depth as the null test (722:7, 732:7). Inside the test's block it would be at 19, and that's where Android's
    `if (m_pTargetEntity) { ... }`, the old `if`/`else` and rr3's braced `if`/`else` all put it. line-diff's shift hunk
    on 728 is gone. The line gaps fit too: the test at 722, then `{`, the store, `break;`, `}` and a blank line, with
    the `new` at 728. The same holds from 732 to 738.
  - **Why the NULL store is the original's.** pNextSubTask already holds NULL, but the asm shows the store. The
    original's null test jumps to the `new`'s own NULL exit (695cfc, `xor eax, eax`), a literal NULL. The default case
    returns the local instead (695d11, `mov eax, edi`). cl only takes the first jump with a store on that path: with a
    bare `break;` it's 2 bytes off (+3b, +83), and with the store in one case only, 1 byte. cl adds no store the source
    lacks ("Statements the asm shows"), and clang drops a redundant one, rows and all. That's the same argument as
    fm1's #2758 (SetEmpty).
  - **Still unexplained:** the test's two columns (7~ 10). Under r15c, `== NULL` gives one column, `!` a gap of 1 and
    `!(...)` a gap of 2. Only `0==` written without spaces gives 3.

**Measured, not fixed:**

- **#3418** (`CTaskComplexDestroyCar::CreateSubTask` 6287a0).
  - libGTASA's pSubTask location list has an empty `[4e5fe8, 4e5fe8): reg4` entry. r15c gives it with
    `CTask *pSubTask = NULL;` and drops it with `CTask *pSubTask;`, so the initialiser is the original's.
  - The cl forms tried are listed in the issue. A FINISHED case written as a return, with no break, with a cast or `0`,
    or in braces is 226 bytes off. The default alone is 186 off, and `default: break;` 205.
  - `default: return NULL;` matches, but r15c then puts the ret's row on the closing brace, where libGTASA has
    `return` at 8939:5.
  - Unlike 695c20, the asm shows no statement here: each path gets its NULL from one `xor eax, eax` either way. Only the
    switch's lowering differs.
- **#983** (`CTaskComplexLeaveCar::CreateNextSubTask` 6419f0). libGTASA has iNewTargetDoor and bPassengerBlocking as
  `const_value 0`.
  - Under r15c, only our `if` tests with the door set unconditionally after them give that. That form is 867 bytes off
    under cl.
  - Android's current text gives a location list (0, 11, 8, 11, 9), and so does our `else`.
  - A new cl match, `{ bPassengerBlocking = true; break; }` with the door after it, gives a list too (0, 10, 11), so I
    didn't make it.
- **#2787** (`CTaskComplexKillCriminal::CreateFirstSubTask` 68dc60): I tried a switch on the model index with identical
  arms, since a folded switch's temporary would explain both the dead store and the 18 rowless lines. It's 1405-1463
  bytes off.
- **#1038** (`IsCarQuickJackPossible` 64ef00): libGTASA's rows stop at 1104 and the next function starts at 1121. That
  leaves room for PC's extra tests, but nothing names the flag.

Read only, with no new lead: #2055, #2193, #2237, #2264, #2686, #3008, #3284. I skipped #2862, which someone had
measured within the last 6 hours.

**How:** a variant's DWARF came from `tools/line-diff.py ADDR --keep DIR` (with the source edited in place and then put
back), then `llvm-dwarfdump --name=<mangled> -c` on `DIR/<addr>/ours1.o`. scratchpad/fm5/kit/tv.py applies (old, new)
variants to a source and runs try-func on the file.
