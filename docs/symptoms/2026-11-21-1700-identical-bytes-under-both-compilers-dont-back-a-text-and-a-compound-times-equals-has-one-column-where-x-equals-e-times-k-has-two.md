# Identical bytes under both compilers don't back a text, and a compound `*=` has one column where `x = e * k` has two

Family: floats

**Symptom:** Android's text for a stretch of a function gives libGTASA's code instruction for instruction under r15c,
and dropped into our file it gives PC's bytes under cl too. It looks like a backed form change. CTimeCycle::
CalcColoursForPoint's ambient scaling is like this (5603d0, ours TimeCycle.cpp:781-786, PC's six `fmul` by
`__real@3b808081`, 1/255, at 5611d1-56124d). Ours divides each truncated value by 255.0f in one statement. Android
(its TimeCycle.cpp:613-626) has six cast statements, then `const float inv255 = 1.0f / 255.0f;`, then six
`*= inv255`. libGTASA's DWARF has `inv255` (1086, const 1/255). In whole-file try-func, Android's form gives the same
bytes and a 1/256 control differs (rvn, #3713), because cl compiles both to the same multiply
([11-16-0931](2026-11-16-0931-a-division-by-a-constant-is-the-same-multiply-but-not-the-same-numbering.md)).

**Try:** read libGTASA's rows against the rows r15c gives Android's text before you land it. Same bytes from both
compilers show only that the form is possible, not that it's the original's: the spelling has to fit the columns as
well. Here it doesn't (rvn's follow-up, kit `~/.cache/gtasa-pc/fm/rvn/tc/both.txt`):

- **The casts:** libGTASA's carry one column each, at the statement's start (1075:2, 1080:2, 1081:2). Android's
  compile puts them at the cast operands (613:30/37/46, 617:36/43/52, 618:35/42/51).
- **The multiplies:** each of libGTASA's carries two columns, a store and a separate multiply (1088:27/78, 1093:32/88,
  1094:31/86). A compound `x *= inv255` gives one column per row (Android's 621:28, 625:34, 626:33). Two columns is
  `x = <expression about 48 characters long> * inv255`.
- **The lines:** the sixth multiply is at 1094, `inv255` + 8, where six one-line statements after it would end at + 6.

So the shape is backed (cast statements, then `inv255` at 1086, then multiply statements), but both halves of
Android's spelling are contradicted. Landing it would need a FAKEMATCH tag, and nothing was changed. The divide that
ours has isn't evidence either way, as cl gives the same code for it. The column-2 casts look like a one-column macro,
and the multiplies like plain assignments of a longer product; that is still undetermined. The same rule applies to
rvn2's (#3716) byte-neutral DWARF locals: a local that gives the same bytes is a lead for the rows, not a change
([11-21-1701](2026-11-21-1701-a-never-compared-functions-missing-dwarf-local-is-mobile-code-a-form-pcs-bytes-rule-out-or-byte-neutral-so-try-the-local-alone.md)).
