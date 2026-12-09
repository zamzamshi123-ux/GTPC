# A ternary on an `||` is stored early, where a bool helper's result keeps both stores and the `jmp`

Folded into docs/decompiling.md#the-block-layout on 2026-11-15.

Family: flow

**Symptom:** a value chosen by a two-test `||` and stored to one place, `g = (t == A || t == B) ? X : Y;`, where the
original has `cmp A; je T; cmp B; jne F; T: mov [g], X; jmp J; F: mov [g], Y; J:`. Ours stores `Y` speculatively
ahead of the second test and overwrites it: `cmp A; je T; cmp B; mov [g], Y; jne J; T: mov [g], X; J:`. The block
log says `retarget over jmp@<line>` for each one. If/else with a store in each arm, the test turned round (`!=` and
`&&`, `!(...)`), constants first and brackets give the same code: cl has already put the `Y` arm first by the time
the registers are allocated.

**Try:** the `||` evaluated as a bool value and then tested. In `CAEPedSpeechAudioEntity::SetUpConversation`
(4e3a00) that's the game's own `CPedType::IsFemaleType(ped->GetPedType())`, and the function matched from 16
instructions off. `((...) ? true : false)`, `(...) == true` and `(...) != false` give the same bytes, so the asm
can't choose between them; libGTASA's line table does. Each test's select row is at an `if`'s condition column
(depth + 5) and the ped's load 23 characters further on, which is the length of `CPedType::IsFemaleType(`. With
that text `tools/line-diff.py` has no hunk left on the six lines. The DWARF lists no IsFemaleType inline: clang's
selects took the caller's line. So a missing inline in `locals.py` doesn't rule a one-line helper out.
