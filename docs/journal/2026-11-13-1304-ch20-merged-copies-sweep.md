# 2026-11-13: the merged-copies sweep over the game's register and slot drafts, four match (ch20)

Task: ch19's mechanism (registers are allocated, and the frame packed, before cross-jumping, so an arm the source has
several times counts that many times and leaves one copy) tried on the game drafts that differ only in registers,
slots or a constant's register.

**Done**

- Every `nonmatching` row outside the claimed areas diffed again (`try-func.py ... --flags /DNONMATCHING --diff`), and
  a generator run over every draft block of the game: each `if (A || B ...) body` as an `if`/`else if` chain (one arm
  per test, 1+rest, rest+1) and each run of `case` labels with one body as a body per label, 127 variants, each
  compared against its file's drafts. Then the allocator's log and block-by-block probe stores on what moved.
- Four drafts match:

| Function | The range that was short | The split | Do the bytes decide it? |
|---|---|---|---|
| `CReplay::IsThisVehicleUsedInRecording` (45de40) | the buffer (86) and the offset (72) against `pPacket` (100), and the index against the switch's value | the vehicle test once per `case` label, six bodies | yes: one body, 1+5, 2+4 and three to five bodies don't match. No tag; Android has no replay code |
| `CTaskComplexSmartFleePoint::ControlSubTask` (65c1e0) | `pReturnTask` (16) against the wander block's `pPed` (21) | `pReturnTask = m_pSubTask` at the end of the direction test's block and in an `else`, where Android has it after the `if` | no: the `if` inverted matches, and probes say five other blocks would do. FAKEMATCH #2237 |
| `CVehicleModelInfo::CreateInstance` (4c9680) | the frame: `pParentFrame` 4 references against `pClump`'s 5 | `GetFrameFromId` from two ifs (bike or BMX, then below boat) | no: 1+2 and three arms match too. FAKEMATCH #2238 |
| `CEntity::IsEntityOccluded` (71fae0) | `bVisible` (48) against the occluder's address (`tv998`, 50) | the first corner's three tests as three arms that each set `bVisible` | the count yes (1+2 and 2+1 don't match), the place no (the fifth corner's test, or the second's or third's in four arms, match too). FAKEMATCH #2244 |

- 65c1e0 also needed both differences as `FromSubtract` (the second was an assignment), and 71fae0 the second and
  third corners as `if (bVisible || ...)`, which the bytes decide (the original's `jne` goes to the store).
- Tried and left: `CTrain::ProcessControl` (6f86a0) goes from 2927 to 1361 bytes with the engine/caboose block in two
  arms, but the copies don't merge and the original has one `test cl, 18h`, so it's only another count-sensitive
  shift of that draft. `IsEnvirinmentMappingSupprted` (5d8980) goes from 23 to 18 with its three tests as an else-if
  chain of returns, the form brt already has in its comment. `MainWndProc` (747eb0): the three button-down cases with a
  `SetCapture` each make `window` a register (379 bytes); the button-up, destroy/close and timer cases split change
  nothing. Every other variant left its draft as it was or made it worse.

**Learned** (docs/symptoms/2026-11-13-1303-*, four files)

- A shared `case` body is a place for copies too, and there the count can be exact: six labels, six bodies.
- A probe store of the short range's variable, one block at a time, says which blocks' references would fix the
  order before any rewriting; the assignment after an `if` moved into both its arms is a statement that adds a block
  without adding code.
- Early returns of the same value don't count: they're joined before the allocator runs.
- A flag's `jne` that lands on the store the other tests share means the flag is in the same `||`.
- Generating the splits beats reading for them: two of the four came from the generator alone.

**Decided**

- 45de40 has no FAKEMATCH tag: only six bodies match, and the matched `FindSizeOfPacket` next to it is written a case
  at a time as well. The other three are tagged, each with an issue, though in 71fae0 the bytes do fix the count.
- For Android (the maintainer's issue to open): `CEntity::IsEntityOccluded`'s second and third corner tests are one
  `||` with `bVisible` first on PC, not three tests inside `if (!bVisible)`; and both of
  `CTaskComplexSmartFleePoint::ControlSubTask`'s differences are `FromSubtract`.

**Next**

- The generator's gaps: an assignment after an `if` moved into both arms, `else if` conditions, case bodies with
  declarations, and the drafts outside `#ifdef NONMATCHING` blocks.
- The RenderWare register drafts of al1's table (75eed0, 8099f0, 809780, 81ea70) under VC6, if its allocator also
  runs before its cross-jumping.
