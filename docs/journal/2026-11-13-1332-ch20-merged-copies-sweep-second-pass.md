# 2026-11-13: the merged-copies sweep, second pass: more generators, one draft closer, the copy constructors (ch20)

Follows 2026-11-13-1304 (#2245, four matches). Nothing matches in this one.

**Done**

- A second generator over every draft block of the game outside the claimed areas, 217 variants: the statement
  after an `if` chain sunk into every arm (an `else` added where there's none), a last statement common to every arm
  hoisted after the chain, `else if` conditions split at `||`, and `if (A && B) X; else Y;` with `Y` in both places.
  It finds #2245's `CTaskComplexSmartFleePoint::ControlSubTask` form again (the check that it works) and one draft
  that moves a long way:
- `CTaskSimpleFight::ProcessPed` (629920, #254) from 1278 bytes to 905, 12 lines of an aligned diff from 55: the
  mouse-aim arm at the end has its own `m_bIsInControl = false; return false;`. One of the two differences its
  comment had (the inlined `GetAvailableComboSet`'s block and its shared `mov al, 4`) is gone. Left: `currentCombo`
  is worked out ahead of the chainsaw test in the original, and declared there `pPed` (44) goes over a temporary
  (41) and takes ebp. Still a draft.
- `pluginEnvAtmCopyConstructorCB` (5d9780) and `pluginEnvMatCopyConstructorCB` (5d9600), #225: ch16's reading measured
  with a probe (a store of `offsetInObject` after the `memcpy` gives the original's registers), and the two-`memcpy`
  forms tried: they give both parameters the original's registers and then don't merge, as the destination's
  first range takes edi. Comments only.
- `MainWndProc` (747eb0, #335): case splits don't do it; its first difference is WM_SIZING's loads, which aren't
  nodes of the allocator's log. Comment only.

| Function | The range that was short | The split | Do the bytes decide it? |
|---|---|---|---|
| `CTaskSimpleFight::ProcessPed` (629920) | the zero constant's register (ebp), and with it the layout of an inlined call | `m_bIsInControl = false; return false;` in the mouse-aim arm as well as after the if | not matched: 12 lines left. The store in all three arms is 20 lines |
| `pluginEnvAtmCopyConstructorCB` (5d9780) | `offsetInObject` (26) is picked after `pDstData` (42), when nothing asks for edi any more | the `memcpy` in both arms of the destination's test | no match: the registers come right, the copies don't merge (50 bytes) |
| `pluginEnvMatCopyConstructorCB` (5d9600) | the same, and `dstObject` (24) behind `offsetInObject` (30) | the same, three ways | no match (80, 81 bytes) |
| `MainWndProc` (747eb0) | not an allocator range | one body per case label | no: `window` becomes a register, or nothing changes |

- Nothing else from the 217 variants: the other drafts stay as they were, get worse, or move by a few dozen bytes
  of a large difference (`CFont::ProcessCurrentString` 766 to 700, `_rwD3D9NativeTextureRead` 1280 to 1177).

**Learned** (docs/symptoms/2026-11-13-1331-*)

- The `pick` scores count other ranges' wishes: a range that isn't coloured yet adds each of its `prefer:` weights to
  that register's score for the ranges live with it. That's what `esi=1` on a parameter's pick is in a function with
  an inline `memcpy`, and why the order two ranges are coloured in can decide a register neither of them gets.
- A probe store after a fixed-register sequence (`rep movs`) tells "live across it" from "scored out of it".

**Decided**

- 629920 keeps the form that's closest (the store and return in the mouse-aim arm), as a draft, with no tag: it
  isn't a match, and the comment says what the form is for.

**Next**

- 629920: something that takes `pPed` under 41 or the end's temporary over 44 with `currentCombo` declared first.
- The copy constructors: a form where `pDstData` is one range and still coloured after `offsetInObject`, or where
  `offsetInObject` is read after the copy without an instruction.
- Job 2's other drafts weren't worked: `_rxD3D9VideoMemoryRasterListRestore` (4cc970), `D3D9RasterClearGeneric`
  (4caea0), `sub_5d8590`, `CustomPipeRenderCB`.
