# A result local's initialiser holds its register on every path that reaches the return without reassigning it

Family: locals

**Symptom:** a `CreateSubTask`-style function matches with a `return` per case, and Android's single return (`CTask *p
= NULL; switch (...) { case X: p = new ...; break; ... } return p;`) moves registers or grows it:

- `CTaskComplexInvestigateDisturbance::CreateNextSubTask` (6749f0): `push edi; xor edi, edi` before the dispatch,
  `push edi` for every 0 argument, `mov eax, edi` at the exit, a compare tree for the original's sub chain (0x1cc
  bytes for 0x1c0);
- `CTaskComplexArrestPed::CreateSubTask` (68cf80): `xor eax, eax` before the dispatch, the operand in `ecx`;
- `CTaskComplexFollowPatrolRoute::CreateSubTask` (670b00): Android's `if (m_pRoute->GetSize() != 0) {...} break;` is 11
  bytes off, the case's loads in `ecx`/`edx` where the original has `eax` and a shared `xor eax, eax` before the exit.

**Why (cl 13, small cases at the game's flags):** the initialiser's value is one live range from the declaration to the
return, over every path that reaches the return without assigning the local. The default edge of the switch is such a
path, and so is any path inside a case that skips its assignment. If the range crosses a call (6749f0's switch operand
is the virtual `GetTaskType()` call, after the `= NULL`), it goes to a callee-saved register, and cl then uses that
register for every other 0 (`push edi`, `cmp eax, edi`). If not, it sits in `eax` across the dispatch and through those
cases' code, so their temporaries take other registers. Each assignment before the return ends the range on its path. cl
does not delete a store of the value the local already holds: `p = NULL;` where p is known to be NULL is a new
definition that cuts the range there, and its 0 is materialised on that path (the shared `xor eax, eax`). When every
path assigns, the initialiser is dead and deleted, and the function is the same, byte for byte, as `return X;` per path.
In the toy cases: `default: p = 0;` gave exactly the per-case returns' bytes, wherever the default was written (first,
middle or last), and so did an uninitialised local with the default; a switch on a parameter kept the 0 in `eax`; a switch on a call kept it in `edi`; and inside a case,
`if (n == 0) p = 0; else {...}` gave exactly `if (n == 0) return 0; else {...}`, while `if (n != 0) {...}` left the
range in `eax` (in 670b00 so did `if (... == 0) break;`, an empty `{}` arm and `if (... == 0) ;`, all 11 bytes off).

**Try:** the single return needs every path to assign. In the real functions (crI, try-func):

- 6749f0: `case TASK_SIMPLE_SCRATCH_HEAD: p = NULL; break;` plus `default: p = NULL; break;` matches, with or without
  the initialiser. With the scratch-head case alone, or an empty one, it's 338 to 357 bytes off.
- 68cf80: `case TASK_FINISHED: pSubTask = NULL; break;` plus the same default matches; without the default, 668 bytes
  off.
- 670b00: `if (m_pRoute->GetSize() == 0) p = NULL; else {...}` matches, and so does
  `if (... != 0) {...} else p = NULL;`.

None of these is backed. libGTASA's DWARF locations for p start at the switch (the initialiser is real, as #3418 found
for DestroyCar), and r15c deletes a same-value `p = NULL;` and a NULL default without a trace. So these are #3418's
class, and the per-case returns stay where libGTASA's epilogue row says one return. Two things to weigh: libGTASA's
inner `if` in 670b00 is 7 lines after the `GetSize()` test (+2 in Android's text), room for an `== 0` arm in braces; and
Android's own text for that function already has a same-value store, `case TASK_FINISHED: p = NULL;`.

**Landed as class U (cnr, #3660):** #3418's ruling puts these stores in class U (an r15c splice gives libGTASA's code,
location lists and scopes with them and without them, and they have no row), so they're plain notes, not tags. cnr
landed the single return in five functions, same bytes: 6749f0 (scratch-head case and default), 68cf80 (FINISHED
case and default), 670b00 (`if (m_pRoute->GetSize() == 0) p = NULL; else {...}`), and two more:

- `CDamageManager::GetDoorStatus(int32)` (6c2250): libGTASA has `uint32 r` (234), 4 from the entry, and one inlined
  `GetDoorStatus` record (247), so one return. The initialiser plus a default storing the same value matches; without
  the default the initialiser's `mov eax, 4` goes ahead of the `ja`:

  ```cpp
      uint32 r = DT_DOOR_MISSING;
      switch (iDoorIndex)
      {
      case CAR_DOOR_LF:
          r = GetDoorStatus(FRONT_LEFT_DOOR);
          break;
      ...
      default:
          r = DT_DOOR_MISSING;
          break;
      }
      return r;
  ```

- `CTaskComplexSequence::CreateNextSubTask` (632c70): one return (3704) and the local `pNextSubTask` (3652). No
  initialiser and a NULL `else` arm on each path, with the repeat count's test NULL arm first, so every path assigns
  and the function is the per-path returns' code:

  ```cpp
      CTask *pNextSubTask;
      ...
          else
          {
              // a repeat count: done once it has gone through that many times
              if (iRepeatProgress == m_iRepeatMode)
                  pNextSubTask = NULL;
              else
                  pNextSubTask = m_tasks[iProgress]->Clone();
          }
      ...
      return pNextSubTask;
  ```

So where libGTASA's epilogue row says one return and only per-path returns matched, look for the case or arm that skips
its assignment and give it the store; r15c folds a same-value store away, so the evidence can't rule it out.
`CStats::GetFatAndMuscleModifier` (559af0) is a lead (open #3645 held the file); `CTaskSimpleFight::ChooseAttackPlayer`
(624710) isn't one, as even Android's text spliced puts the epilogue on the brace and no single-return form cl takes
was found.
