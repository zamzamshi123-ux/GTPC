# Most line-diff hunks are shared, mobile or pairing noise, and no large row-backed class is left

Family: tools

**Symptom:** a whole-tree line-diff sweep (`tools/line-diff.py` with p3e's v5 prelude) gives tens of thousands of hunks,
and a class of them looks like a mechanical fix waiting to be applied (an unpaired statement, a nesting depth, a
one-character keyword offset).

**Try:** subtract before reading. lhd (#3594) swept 9,182 comparable functions (of 17,042 matched src/Game .cpp ones)
and took away, in order:

| step | hunks left |
|-|-|
| all hunks | 79,449 |
| Android's own text has the same hunk | 13,958 |
| Android has some hunk on the same original line (the original differs from both) | 5,844 (ours alone, 1,128 functions) |
| mobile or PC-only code (1,395), FAKEMATCH-tagged lines (44), noise (1,040: inlined header rows, merged tails and braces, same text with other columns, clang pairing two stores) | 3,365 in 796 functions |

The residual, by class: unpaired statement 1,464, original line ours lacks 688 (mostly mobile: save/load, compressed
collision, widgets), nesting depth 446, identifier 160, split/merge 123, macro against expression 118, access path 89,
condition 75, order and return form 46, small 39. Every eligible one in the mechanical classes (order, brackets, casts,
types) was measured, and the rest needed reading one by one:

- **Unpaired statement:** unp (#3601) re-paired the statements by normalised text (difflib over the two functions'
  statement keys, with each statement's chain of enclosing headers): 1,157 of 1,464 (79%) are the same statement in
  the same order and block, unpaired only because something next to it differs; 183 (12%) are the nesting-depth class;
  124 (8%) are real moves or counts, mostly mobile or PC-only. Five row-order fixes landed.
- **Nesting depth:** never a re-indent; each is another enclosing structure (an early return against an if-block, an
  `else`, a `case` level). nst (#3602) read 75 functions: 29 changed with the same bytes, 17 already fit, 13 were
  mobile or noise, 15 undetermined (mixed whitespace,
  [11-19-2311](2026-11-19-2311-a-column-that-stays-put-whatever-the-blocks-depth-is-the-lines-own-mixed-whitespace.md)),
  1 cl-needs-ours.
- **A one-character `kw` offset on an `if` line** is usually the file's `if(` spelling: `if(` at depth d+1 has the
  same condition column as `if (` at depth d. Check the function's other `if` lines and a store's `=` or a call's
  column in the same block first
  ([11-16-1042](2026-11-16-1042-a-columns-depth-is-settled-by-a-neighbouring-call-and-a-loads-line-by-where-the-global-is-read.md)).
  ChooseDJBanterIndex (3151:5, 3153:6, 3155:7) and CEntity::RenderEffects are depths 1-3 spelled `if(`, as ours.
- **Identifier, macro and access path:** mac (#3599) found almost all pairing noise, mobile code or wrapped-call layout;
  one landed.

lhd's `fm/lhd/cls-all.json` has every hunk with its class, and unp's `fm/unp/unp4.json` the unpaired ones re-paired.
