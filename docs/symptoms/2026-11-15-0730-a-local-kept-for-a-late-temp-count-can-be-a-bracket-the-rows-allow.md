# A local kept only for a late-temp count can be a bracket that libGTASA's rows allow

Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.

Family: operand order

**Symptom:** a tag keeps a named local (or a dead temporary, or a repeated expression) that Android doesn't have,
because without it a product pair or a sum elsewhere in the function loads its operands the other way round. The commute
log shows the pair ranked by C2 late temporaries (`[tvN+0]`, minor rank `(N mod 4) << 14`), so the local works only as
"one more node" ahead of where those temporaries are made (#2579).

**Try:** Android's text plus single brackets round arithmetic, one at a time, scored with the batch compiler
(`helpers/fmE3/run.py <spec>` with `brk.py` and a `spec_<issue>.py` that gives Android's text; it brackets right-hand
sides, compare sides and simple products). A paren node is one late temporary if its value is new, so a bracket can
replace the local. Then run `tools/line-diff.py <src> <addr> --text <variant>` on each bracket that matches: a bracket
round a whole right-hand side has no column of its own and shifts every column of its line alike, so the rows can't
refute it, while one that sits after another column of the line moves the columns behind it and shows as a `shift` or
`col` hunk. Keep only a bracket with no hunk of ours alone.

Seen in `CBrightLights::Render` (7241c0, FAKEMATCH #2206): the `Angle` local moved the big light's member-pointer
temporaries (made in the loop optimiser, after the whole function's value numbering) by one. Of 42 single brackets on
Android's text, most moved them too but also flipped the small light's `X`/`Z` pair; only the brackets round X's or Z's
product gave the original's bytes, and line-diff left no hunk for X's (`float X = (CMaths::Sin(Vertex * (PI / 4.0f)) *
Size);`) and a `shift` for Z's, where the Angle local's form has two hunks (2035, 2036).

The same check refutes brackets: `ProcessAIHeli` (4fee20, #2302) has `(xy + 1.0f)` with one pair in libGTASA's rows (the
`*` sits eight columns after the `+`, not fourteen), and its untagged `(20.0f * AudioLog10(DistantLinearVolume)) +` is
two columns too long at the second `+`.
