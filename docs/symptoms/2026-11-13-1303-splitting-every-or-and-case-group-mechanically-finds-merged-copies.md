# Splitting every `||` and every shared case body, one at a time, finds merged copies

Folded into docs/decompiling.md#closing-a-near-miss on 2026-11-14.

Family: tools

**Symptom:** a draft differs only in registers or stack slots and nobody knows which statement was written twice
(2026-11-13-1204, 2026-11-13-0710): the allocator's or the frame's log says a range is a reference or two short, and
the listing has one copy of everything.

**Try:** generate the candidates instead of reading for them. For each draft block (`#ifdef NONMATCHING`), take every
`if (A || B ...) body` whose body is short and write it as an `if`/`else if` chain with the body in each arm (one arm
per test, and for three or more tests also 1+rest and rest+1), and every run of `case` labels sharing a body that ends
in `break` or `return` as one body per label; compile each variant alone and compare every draft of the file against
its baseline. 127 variants over the game's drafts (ch20, 2026-11-13) ran in under an hour and gave two matches nobody
had found by reading: `CVehicleModelInfo::CreateInstance` (4c9680, two stack slots: `GetFrameFromId` from two ifs,
FAKEMATCH #2238) and `CEntity::IsEntityOccluded` (71fae0, from 1055 bytes to 2: #2244). A variant that halves a big
draft's bytes without matching isn't one of these: `CTrain::ProcessControl` (6f86a0) went from 2927 to 1361 with its
engine/caboose block split, but the copies don't merge (the original has one `test cl, 18h`), so it was only another
of that draft's count-sensitive shifts. What the generator doesn't reach: an assignment after an `if` moved into both
arms (2026-11-13-1303-a-probe-store-*), `else if` conditions, and bodies with declarations (they need braces).
`return` bodies are a waste of variants, as returns are joined before allocation.
