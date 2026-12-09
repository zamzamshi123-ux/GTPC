# A switch whose returns are one `return pSubTask;` needs a default to keep cl's compare tree

Family: flow

**Symptom:** a `CreateSubTask` written as Android has it, `pSubTask = new X; break;` per case and one `return
pSubTask;`, is 226 to 949 bytes off (`CTaskComplexDestroyCar`, 6287a0: 226; `CTaskComplexLeaveCar`, 641530: 949), where
our `return new X;` per case matched. With three case values cl 13 gives `sub ecx, 0x2c0; je; sub ecx, 0x12c; je; dec
ecx; jne` (DestroyCar) where the original has a compare tree (`cmp eax, 0x3ed; jg default; je ...`).

**Try:** keep the one return, as libGTASA's rows back it: the DWARF has a `pSubTask` local on the line before each
switch and the final return its own row (TaskCar.cpp:4968:5, TaskAttack.cpp:8939:5). Then give the `TASK_FINISHED`
case and a `default` each `pSubTask = NULL; break;` (#3417):

```cpp
    case CTaskTypes::TASK_FINISHED:
        pSubTask = NULL;
        break;
    default:
        pSubTask = NULL;
        break;
    }
    return pSubTask;
```

Four values make C2 write the tree, and the two NULL paths merge as in the original (see
[11-14-1103](2026-11-14-1103-cl13-lowers-a-small-switch-as-a-sub-chain-only-when-a-delta-is-1-or-2.md) for the
lowering). It matched in six functions. Tried in DestroyCar without the default (#3418): the FINISHED NULL alone 226
bytes, an empty FINISHED case 205, `case TASK_FINISHED: default:` sharing one body 186, `default: break;` 226, FINISHED
moved first 226.

The default stays tagged (FAKEMATCH #3418, #3419): libGTASA's code has one `movs r4, #0` before the dispatch and no
row between the last case and the return. Its 7 to 11 lines there (Android's text has 3) leave room for a default but
don't show one, and room isn't evidence (as with
[11-14-1326](2026-11-14-1326-row-less-lines-between-two-rows-can-hold-a-test-clang-proves-false.md)).

In five of the six functions the tree comes without the default (crD, 2026-11-20). What the default does there is make
the `= NULL` initialiser dead. Without it, cl keeps the NULL live in `eax` across the dispatch (`xor eax, eax` first,
the operand in `ecx`), and the default path reaches the epilogue with no `xor`. The original has the operand in `eax`
and one `xor eax, eax` on the shared NULL exit (KillPedOnFootMelee 626ac0, DestroyCarMelee 628a70, DestroyCarArmed
628da0, GoToCarDoorAndStandStill 64a5f0). In DestroyCar it's both: a case with a body of its own counts as a value at
lowering, even when that body is the default's, so `case TASK_FINISHED:` plus the default makes 4 values (a tree),
where `case TASK_FINISHED: default:` on one body makes 3 (a sub chain). Splice test (r15c, Android's files): with the
default added, all six give libGTASA's code and pass dwcmp `--loclists --inlined --scopes`. Their rows differ only in
that the later rows move down by the lines added, so libGTASA can't tell the default from Android's text (#3418).
