# A DWARF block under an `if` doesn't brace PC's body when the exe has the early-return layout

Family: flow

**Symptom:** libGTASA's DWARF puts a local in a lexical block after an `if`, where ours returns early and declares it at
function scope, so [11-14-0233](2026-11-14-0233-a-dwarf-lexical-block-round-the-rest-of-a-body-is-an-if-not-an-early-return.md)'s
rule says to nest the rest of the body. `CTaskComplexFollowLeaderAnyMeans::ControlSubTask` (696da0,
TaskSeekEntity.cpp:355-365) has `if (m_pLeader == NULL) return NULL;` and a function-scope `pReturnTask`. The DWARF has
`pReturnTask` (548:22) at depth 2, in a block under `if (m_pLeader)` (542), as aud21 (#3789) found.

**Try:** let the exe's layout decide, not the block alone. Under cl 13 `if (p) { body } return NULL;` lays the body
first, with a `je` over it to the `return NULL`. 696da0 tests with `jne` to the body and falls through to `xor eax, eax;
ret 4`, the early-return form's layout. lds12 (#3799) tried the braced forms, `if (m_pLeader) { ... }` with nested ifs
or an `&&`, and each was 58 bytes off. An `else { }` round the body might give the order, but nothing backs one. So
the block is mobile's text, and PC's code doesn't follow it here. In 62e540's case the nested form matched. Here the
early return does, so ours stays. Try the nested form whenever the DWARF has the block, and keep it only if the bytes
do.
