# Clang puts a constructor's or destructor's body in a lexical block of its own, so a local in that block was declared at function scope

Family: locals

**Symptom:** a scope comparison against libGTASA's DWARF says a constructor's or destructor's local is in a block where
ours (and Android's text) has it at function scope, which reads like a lead to move it into a nested `{ ... }`.
`CEntityScanner::CEntityScanner` (inline in PedIntelligence.h:46-55) is one of these: libGTASA's C2 DIE (abstract
0x00d82957, decl_line 238) has `i` (240) inside a `DW_TAG_lexical_block`, while ours and Android's
(PedIntelligence.cpp:273-282) declare `int i;` as the body's first line, ahead of the `for`.

**Try:** don't read the block as nesting in a C2/D2 DIE. r15c clang gives every constructor and destructor body its own
lexical block: compiling Android's PedIntelligence.cpp with r15c (`~/.cache/gtasa-pc/fm/vdep/acc.sh`) gives
`_ZN14CEntityScannerC2Ev` the same tree, `i` (275) in a block under the subprogram, from a function-scope declaration.
Over all of libGTASA's subprogram DIEs with a variable or a block (nol5's `dw.pickle`), none of the 182 C2/D2 ones has a
variable directly under the subprogram (172 have one block, 10 several), where 9,910 of 11,814 other functions do. So a
constructor's top-level locals sit one level deeper than a function's: compare them at block depth 1 as function scope,
and only a second block means a nested scope. dwl (#3788) left CEntityScanner's and CRealTimeShadowManager's
constructors unchanged on this reading.

A loop counter in a constructor gets no second block either way. abs (#3827) spliced the `CQuadTreeNode` constructor,
and `int32 i; for (i = 0; ...)` and `for (int32 i = 0; ...)` both put `i` at depth 1. So the depth can't tell a
constructor's for-init counter from a declared one, where it can in a concrete function
([11-20-2154](2026-11-20-2154-a-for-init-counter-gets-its-own-block-even-when-the-loop-is-the-whole-body-and-the-dwarf-dump-finds-the-loops-line-diff-cant-map.md)).
Only the declaration's line and the header's columns can choose there.
