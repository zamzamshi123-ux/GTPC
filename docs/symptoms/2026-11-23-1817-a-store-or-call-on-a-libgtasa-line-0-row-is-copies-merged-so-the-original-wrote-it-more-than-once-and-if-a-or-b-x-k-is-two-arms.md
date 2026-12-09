# A store or call on a libGTASA line-0 row is copies merged, so the original wrote it more than once, and `if (A || B) x = k;` is two arms

Family: flow

**Symptom:** ours writes a store or call once, after an if/else or at the end of a function, and libGTASA's rows have
it on line 0 (`file:0:col`) rather than on a line of its own. Or ours tests `if (A || B) x = k;`, libGTASA has A and B
on different lines, and the store is on line 0. cl 13 gives the same bytes either way.

**Try:** write the code once per place the original had it, and splice each shape to find where those places are.
clang 5 gives code merged from several identical source lines a line-0 row, while code that exists once keeps its real
line. lbl used this to tell a goto from a duplicated tail
([11-23-1635](2026-11-23-1635-clang-5-emits-no-label-dies-so-libgtasas-dwarf-cant-back-or-rule-out-a-goto-but-a-splice-tells-a-goto-from-a-duplicated-tail-by-its-line-0-row.md)).
tal (#3964) ran it over every accepted cl 13 function in cov's tables. 7,394 of libGTASA's 10,279 table functions have
a line-0 run, mostly phi copies and branches. 1,366 have one holding a store, call or return. tal compiled those, and
every function whose text repeats a statement (2,617 in all), aligned each r15c splice with libGTASA's instructions,
and listed the runs where one side is line 0 and the other has a real line (`~/.cache/gtasa-pc/fm/tal/`: `kit/tails.py`,
`out/summ2.txt`, `kit/view.py` for context). Five functions changed, all with the same bytes, and each splice gives as
many line-0 rows as libGTASA's:

- `COctTree::ReduceTree` (5a7040): `ms_level--` (`ldr; subs; str`) is on 0:12, just before the closing brace's 185:1.
  So the `branches < 2` arm, whose lines 169-176 Android's comment says "leave no code", has its own `ms_level--;
  return;`. Ours had an empty arm and an else (OctTree.cpp:116-129).
- `CMenuManager::SwapTexturesRound` (5730a0): the `PopCurrentTxd` call and the `b.w` to `IHaveUsedStreamingMemory`'s
  PLT stub have no real-line row. They are on 0:4, merged with both arms' last loop iteration. Each arm now ends with
  the pair. Ours had one copy after the if/else (Frontend.cpp:271-272, 295-296).
- `CTaskComplexPartner::StreamRequiredAnims` (682310): `strb.w r0, [r4, #0x6e]` (`m_animsReferenced = true`) is on
  0:5, after `AddAnimBlockRef` on 630:5 and before the `pop` on 635:1. Ours wrote the store once, after an `if
  (strcmp(...) != 0) {...}` that wrapped the rest of the function.

**A line-0 row says the copies were merged, not where they were.** Only a splice of each candidate shape settles that,
and the shape must also keep the DWARF's scopes. StreamRequiredAnims' `blockIndex` (622) and `pAnimBlock` (623) are in
a lexical block. Android's text, with the empty-string test storing and returning and both locals at function level,
gives libGTASA's one line-0 row, but it contradicts the block. An outer `else { ... }` around our inner `return;`
merges the epilogue's `pop` too, so that goes to line 0, where libGTASA has it on 635. An outer `else` around Android's
inner `if (...) { Request } else { Add; store }` gives no run, one line-0 row, and the locals in a block, so that
landed. Check the lexical blocks before moving a declaration out of an arm. aud37 (#3981) later found that the first
test wraps the rest: libGTASA has `m_animsReferenced`'s compare on 614:6 and its load on 614:7, which is `if
(!m_animsReferenced)`, and the rows after it sit a tab deeper than an early return puts them (616:7, 624:8). So the
outer `else` became that `if`'s body, with tal's arms and block inside it unchanged (TaskPartner.cpp:371-394).

**`if (A || B) x = k;` with A and B on different lines and the store on line 0 is `if (A) x = k; else if (B) x = k;`.**
`CTaskComplexWander::ScanForBlockedNodes` (674560) has the call test on 3291:9, then the inlined node compare, then
3296:14, and `ldrb; orr #0x8; strb` (`m_bAllNodesBlocked = true`) on 0:14 (TaskGoTo.cpp:2160-2163). Two separate `if`s
are ruled out: r15c evaluates B after the first store and gives other code (ratio 0.892, one line-0 row against
libGTASA's two). The `else if` gives libGTASA's code and rows exactly, and cl 13 the same bytes.
`CEventDamage::ComputeDamageAnim` (4b3fc0)'s in-vehicle `m_bFallDown` test is the same split: the melee test is on
3119, `GetWeaponDamage() > 50` on 3121:11, and `orr r0, r0, #0x2` stores on 0:11 (Events.cpp:1959-1963).

tal left two leads. `CShadowCamera::Create`'s `Destroy(); return NULL;` is line 0 (`blx Destroy; movs r0, #0x0` on
0:1, between two copies of the 102:1 epilogue), so the original repeats it for each failure, but where the copies sit
wasn't read. `CAEVehicleAudioEntity::ProcessNitro`'s two closing stores are line 0 too. tal2 (#3971) has since landed
both, and checked many of the 24 runs where ours is line 0 and libGTASA has a real line. Those weren't checked by tal,
and many turned out to be inlining or mobile revisions rather than source shapes. How tal2 placed the copies is in
[11-23-2046](2026-11-23-2046-a-line-0-tails-copies-go-where-the-rows-leave-exactly-their-lines-one-guard-per-test-both-arms-for-a-store-the-false-path-runs-and-an-ours-only-line-0-store-is-statement-order.md).
