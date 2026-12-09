# 2026-11-12: game near-miss pass 3 b, statement-level batch variants

**Done:** the even ranks of the 60 closest game drafts (40-1500 bytes, units outside our open PRs) with a cl 13
adaptation of the RenderWare batch scorer (`~/.cache/gtasa-pc/helpers/gp3b/`): a member function's variants compile
as members of a derived struct (the class's header befriends them for the compile), hundreds per try-func run, each
scored by normalised instruction count. Generators: break/return, `R = e; break;` -> `return e;`, dropped returns,
`T x; x = e;`, case-label splits before/after their group, sinks/hoists, tail merges, else wrap/unwrap, arm flips,
swaps, every statement moved to every position, loop-increment placement, brackets round every call of one callee,
valued-locals probes, accessor subsets, with a greedy driver. A whole-file runner (`bt.run_file`) scores changes to
same-file callees and headers against several functions at once.

**Learned:** see symptoms 2026-11-12-1357 to -1400. The biggest single source of matches was the shape of a same-file
callee cl inlines (three functions), then case splits, loop forms and two-move greedy combinations; register-argument
statics whose callers are drafts match once those callers are compiled. Drafts whose difference is an x87 operand order
or one integer instruction scheduled a slot early (4e2ee0, 506800, 61d0b0, 6feda0) didn't move under any
statement-level change.

**Next:** run `bt.run_file` over the same-file callees of the remaining drafts that inline helpers (6085e0's IsVacant
and Flush, 61d0b0's GetStrikeDamage), and the greedy `move` + `lone` combination over drafts that had only one-step
searches.
