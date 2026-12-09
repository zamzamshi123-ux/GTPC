# A switch compares in ascending order before any case body, so an interleaved or unsorted chain is an if chain

Family: flow

**Symptom:** libGTASA's rows show a `switch` (a `tbb` on the switch line, or a compare chain at the `switch` keyword's
column), PC's code is a compare chain, and every switch you try under cl 13 gives a jump table, a byte-indexed table or a
chain of subtractions instead. Typical shapes on PC: `cmp x, k; jne next` with the case body straight after its compare,
or compares in an order that isn't ascending.

**Try:** read the chain's layout before trying switch spellings. Measured on 13.00.9466 at the build's flags (crP, kit
in `~/.cache/gtasa-pc/research/crP/`: gen.py, cc.sh, dis.sh, tests t/m1-m7.cpp and t/tl.cpp). However a switch is
lowered, its dispatch comes first and in value order:

- a compare chain (2 or 3 targets with no gap of 1 or 2) tests the values in ascending order, whatever the order the
  cases are written in (`case 16: case 10: case 13:` gives `cmp 10; je; cmp 13; je; cmp 16; jne default`), and every
  compare but the last is a `je` to its case. The last case's body follows the chain and the others come after it, so
  no case body sits between two compares, even with big bodies;
- a chain of subtractions is ascending by construction (`sub eax, 0; je; sub eax, 2; je`);
- a compare tree starts at its pivot (10, 3000, 5000, 7000, 9000 in any order: `cmp eax, 5000` first);
- a table starts with its range test.

An if/else chain keeps the source's test order and puts each arm straight after its test (`cmp; jne next; body`). So a
chain whose first compare isn't the smallest value, or with a case body between two compares, can't be a switch under
cl 13 (one-case switches aside: cl keeps those as written, see
[11-20-1528](2026-11-20-1528-a-one-case-switch-that-returns-is-if-x-ne-k-return-b-return-a-under-cl.md)). None of these
changed the lowering of any switch in a 344-function matrix (t/m1): the operand's type (`int`, `signed char`, `unsigned
char`, `short`, `unsigned short`, `unsigned int`), a cast of the operand to any of them, a `default:` (absent, empty,
first or last), the case order, case bodies that return, call or assign and break. Nor did fallthrough between cases,
`__assume(0)` in the default (which drops the range test), a range test ahead of the switch, or 300 calls ahead of it
in the same function. An `__int64` operand keeps the table, and turns a chain of subtractions into ascending `cmp eax,
k; jne; test edx, edx; je` pairs after a `cdq`, still all ahead of the bodies. Only the targets and the values count
([11-20-0136](2026-11-20-0136-a-switch-with-four-or-more-targets-takes-a-direct-or-byte-indexed-table-by-its-span.md),
[11-14-1103](2026-11-14-1103-cl13-lowers-a-small-switch-as-a-sub-chain-only-when-a-delta-is-1-or-2.md)). Under /O1 cl
writes chains of subtractions up to 7 targets and tables only from 8, but the game is built /O2.

This settles the switches that #3403 lists as cl-needs-ours. PC's text there is an if chain, unlike mobile's, so ours
stays:

- `CTaskSimpleFight::GetHitLevel` (5bd360): PC compares `'H'`, `'L'`, `'G'`, `'B'` (0x48, 0x4c, 0x47, 0x42) in
  Android's case order, each `cmp al, k; jne` followed by its return. No switch tests 0x48 first, and the four values
  take a byte-indexed table under every spelling above.
- `CWeaponInfo::GetWeaponInfo` (743c60): 0 to 3 are ascending, but each compare's `jne` jumps past its arm. Four targets
  over a span of 4 take a direct table every time.
- `CClothes::RequestMotionGroupAnims` (5a8120): 0x37 and 0x38 give `sub eax, 0x37; je; dec eax; je` from a switch, where
  PC has `cmp ebx, 0x37; jne` and then `cmp ebx, 0x38`, with the `add edi, 0x63e7` that both later arms share moved
  between the two compares.
- `CTrafficLights::DisplayActualLight`'s ped lights (49dab0, #2808's PedLight): PC tests `cmp eax, 2` (RED) and then
  `test eax, eax` (GREEN). Android's `switch (LightForPeds())` with its `default:` falling into GREEN gives `sub eax, 0;
  je; sub eax, 2; je` (t/tl.cpp), and so do the other four switches on 0 and 2 or on 0, 1 and 2 tried there (an
`(int)` cast, the cases reordered, GREEN's draw repeated in the default, YELLOW as a case of its own). PC's dispatch is our if chain over one value,
  which the original must have kept in a local, since calling `LightForPeds()` in both tests inlines it twice.
