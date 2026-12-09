# A line-0 tail's copies go where the rows leave exactly their lines: one guard per test, both arms for a store the false path runs, and an ours-only line-0 store is statement order

Family: flow

**Symptom:** libGTASA has a store, a call or a `return` on a line-0 row, so the original wrote it more than once
([11-23-1817](2026-11-23-1817-a-store-or-call-on-a-libgtasa-line-0-row-is-copies-merged-so-the-original-wrote-it-more-than-once-and-if-a-or-b-x-k-is-two-arms.md)),
but that row doesn't say where the copies were. Or a splice of ours puts a store on line 0 where libGTASA has it on a
real line.

**Try:** place the copies where libGTASA's row steps leave exactly the lines they need, splice that text tab-indented
into Android's file, and check that the line-0 rows and every other row's line step come out as libGTASA's. tal2
(#3971) landed three functions this way, all with the same bytes (kit `~/.cache/gtasa-pc/fm/tal2/kit/side.py`, which
prints ours and libGTASA's instructions side by side with line:col round each line-0 event):

- **A failure tail on line 0, with a `{`/call/`return`/`}` gap after each test, is one guard per test.**
  `CShadowCamera::Create` (705b60) has `blx Destroy; movs r0, #0x0` on 0:1, between two copies of the 102:1 epilogue.
  The camera and frame tests nest (70:8, then the frame on 71 and its test on 72:12). After them the raster test is
  on 77:7 with the next code on 82:4, and the texture test is on 85:16 with the next code on 90:13. Each gap is
  exactly four lines. The success return is on 95:21 and the closing brace on 102, which leaves room for the two
  closing braces and one final `Destroy(); return NULL;`, but not for else arms. So the raster and texture tests are
  guards, `if (!raster) { Destroy(); return NULL; }` and the same for the texture, ahead of that final copy
  (RealTimeShadow.cpp:52-64, 74-76). The splice puts Destroy on line 0 and steps every other row as libGTASA's does.
  RealTimeShadow.cpp mixes its whitespace
  ([11-19-2311](2026-11-19-2311-a-column-that-stays-put-whatever-the-blocks-depth-is-the-lines-own-mixed-whitespace.md)),
  so tal2 made no claim about where the braces go.
- **A line-0 store that the flag-false path also runs is in both arms.** LLVM merges stores but never adds one, so
  if the path that skips the arm still stores, the source stored there too. In
  `CAEVehicleAudioEntity::ProcessNitro` (4fb070), the test `ldrb.w r0, [r4, #0x244]; cbz` is on 10567:11, which is
  `else if (` one tab in. Its false branch goes straight to the line-0 stores of -1.0f to `m_CurrentNitroRatio` and
  0 to `m_bNitroOnLastFrame`, the same stores the true path reaches after its two inlined sound stops (3902-3904).
  So both arms store both: `else if (m_bNitroOnLastFrame) { Stop; Stop; FALSE; -1.0f; } else { FALSE; -1.0f; }`
  (AEVehicleAudioEntity.cpp:7606-7619). The splice gives libGTASA's instructions, both stores on line 0, and the
  steps from the calls to the closing brace (10571 to 10580).
- **A store that only ours puts on line 0, the last of several in another order than libGTASA's rows, is statement
  order, not a copy count.** In `CMenuManager::DrawControllerSetupScreen` (57f300), the click arm's rows are 816:20
  (`MouseInBounds = NO_SELECTION`, `movs r1, #0x10; str`), 817:29 and 818:26 (`m_EditingControlOptions` and
  `m_bJustEnteredOption`), and 819:19 (`pControlEdit`). The else arm's copy is on 821:25, a real line. Ours set
  `MouseInBounds` last, and r15c merged that store with the else arm's into one line-0 store. With the store moved
  first, as the rows have it, the rows come out the same and the line-0 store is gone (Frontend_PC.cpp:2083-2086, 2090).

**What isn't a source shape.** Most runs where only ours is on line 0 came from something else: a callee inlined on one
side only (script11's GetRecordedEventForScript at 2436, TaskCarAccessories' CreateSubTask), a mobile revision
(PlayerControlDucked's SetMoveState, LoadIniFile's vmax/vmin clamps), a low ratio, or only `__stack_chk_fail`. Check the
side-by-side before reading a run as a missing copy. One lead stays. `CEntity::ResolveReferences` (571a40) has the
`pNext` load and the NULL store together on 396:20 (`ldr r1, [r2]; str r3, [r2, #0x4]`), which is written once, while
our pre-loop copy of the store is line 0 under r15c. Android's single-copy `while (pRef)` gives libGTASA's rows but is
61 bytes off under cl 13, because PC tests `pLastRef->pNext` before advancing, so ours stays and isn't tagged. tal2's
table is in `~/.cache/gtasa-pc/fm/tal2-result.txt`.
