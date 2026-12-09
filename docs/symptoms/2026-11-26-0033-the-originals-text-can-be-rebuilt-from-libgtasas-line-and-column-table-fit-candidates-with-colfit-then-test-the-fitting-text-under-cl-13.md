# The original's text can be rebuilt from libGTASA's line and column table: fit candidates with colfit, then test the fitting text under cl 13

Family: tools

**Symptom:** a FAKEMATCH tag has been "proved blocked": every readable form tried misses the bytes, and only the
pad, dead block or always-true test matches. But the original's own text, compiled by cl 13, gives the original's
bytes by definition, so at least one readable form exists, and the forms tried were ours or Android's. Android's text
is a decompilation matched to libGTASA's bytes, not to its text. On functions whose bytes it matches exactly, it fits
only a fraction of libGTASA's rows: CSkidmarks::Render 18 of 111, CTimer::Update 23 of 107 (89 once retabbed),
CWeather::Update 88 of 654 (412 retabbed).

**Try:** rebuild the original's spelling from libGTASA's rows and columns, then compile that text with cl 13. libGTASA
is the same source compiled by Android NDK r15c's clang with `-g`. Its line table gives every instruction a line and a
column, and the columns, once calibrated
([11-26-0033 conventions](2026-11-26-0033-where-r15c-puts-each-constructs-row-the-column-conventions-round-4-calibrated.md)),
pin operand lengths, spacing, bracket positions, member-versus-local reads, statement splits and order, and macros.
Round 4 (2026-11-25, r4a to r4g, [journal](../journal/2026-11-26-0047-doc55-round-4-the-originals-text-from-libgtasas-columns-eight-issues-closed-one-reopened.md))
closed seven issues this way (#2730, #2291, #3258, #3175, #2671, #2356, #2751), each with the same bytes and no tag.
#2291 has since been reopened for its bracket counts (below). #2730 had been "proved blocked" in round 3. The steps,
per tagged site:

1. Take Android's text for the function, tab-indented: `colfit.py FUNC --retab 4 --emit my.txt`.
2. Run `colfit.py FUNC my.txt` and edit `my.txt` until the rows fit: lengths, spacing, brackets, line splits,
   statement order, locals, macros. One column over a whole expression means a macro.
3. Port the fitting text to PC: keep PC's types and calls, and drop mobile-only paths (touch input, `bool` parameters
   mobile added).
4. Compile it with cl 13 (`try-func.py`). If it matches, it is the original's form: land it with no tag and cite the
   columns in the comment. If it doesn't, the cl 13 difference is a PC/mobile difference or a mobile edit, which is
   new evidence for the issue.

**colfit.** colk (2026-11-25) wrote `~/.cache/gtasa-pc/fm/colk/colfit.py` for this round. It lives in the coordinator's
cache, not in the repo, and its paths are this machine's (Android's checkout, the nix NDK). Its full help is the
docstring at the top of the file (`colfit.py -h`), and `colk/selftest.sh` re-runs its validation in about 3 seconds.
Usage:

```
colfit.py FUNC [CANDIDATE] [--retab 4] [--emit FILE] [--all] [--lines A-B] [--rows] [--inl] [--quiet]
          [--align auto|offset|order] [--anchor CANDLINE=LIBLINE] [--src ANDROID_FILE] [--whole|--splice]
```

FUNC is libGTASA's symbol, mangled or demangled (`CSkidmarks::Render`, `RpClumpCreate`). CANDIDATE is one function
definition (or a `{ body }`) that colfit splices into a copy of Android's file for FUNC in place of Android's
definition, or a whole .cpp with `--whole`. With no CANDIDATE it scores Android's own text. A function Android's file
doesn't define gets the candidate appended (`--src` picks a file with the right includes), and a header inline is
compiled through a .cpp of its unit with `--src F --whole`. For each candidate line colfit prints the text, caret
lines (`=` both have the column, `L` only libGTASA, `C` only the candidate), pairs such as
`lib 23 != cand 32 (-9)  cand 32 is 'Type'` (the construct `Type` starts 9 characters earlier in the original),
`MACRO?` hints, `inl NAME` rows for inlined calls, `ORDER:` lines for statements the original had in another order,
and a `SCORE` of rows matched against libGTASA's row count. Lines that fit fully are hidden unless `--all` is given.
It takes 0.1 to 1.5 seconds a run, and 7 agents can use it at once.

To rebuild it from Android's tools (`../gtasa-android/tools/lines.py` and fm's `rwdw2/acc.sh`):

- Compile with acc.sh's flags, which are libGTASA's armv7 flags (`-O2 -g -mthumb -mfpu=neon -mfloat-abi=softfp
  -fno-strict-aliasing -fno-exceptions -fno-rtti -ffinite-math-only -std=gnu++14 ...`, with Android's include paths).
  Add `-iquote` for the Android file's own directory, because a copy outside `../gtasa-android/src` can't find its quote
  includes otherwise. Splice the candidate into a copy of Android's file. A `#line N` directive with no file name in
  front of it puts the candidate at the original's line numbers (r4d). Link the object with the NDK's gold, allowing
  undefined symbols, so that its DWARF has real addresses and reads like libGTASA's.
- Read libGTASA's rows with `lines.py libGTASA.so MANGLED --cols` (which looks up each address with
  `llvm-dwarfdump --lookup`) and the candidate's with `llvm-dwarfdump --debug-line`. Fold the rows inside each
  `DW_TAG_inlined_subroutine` into one column-less row at its `DW_AT_call_line`, so that header code neither hides
  nor fakes the function's own columns.
- Pair the lines by aligning the two instruction streams, with branch targets and literal-pool words normalised: each
  aligned instruction votes for a libGTASA line to candidate line pair, and the best monotone pairing wins. Then align
  the deduplicated (line, column) rows of each pair in address order and print the differences. When the
  instructions are identical (`same instructions`), the pairing is exact.

Smaller kits do parts of this: r4b's `fm/r4b/kit/colcmp.py` (per-line column table) and `rowpair.py` (where a
byte-matched Android object can't be the original's spelling), and r4c's `fm/r4c/kit/rc.py` (row sequences) and
`l0.py` (line-0 rows, [11-26-0033 flag](2026-11-26-0033-a-folded-flag-test-can-be-the-originals-test-of-a-flag-it-sets-in-both-arms-and-libgtasas-line-0-stores-show-it.md)).

**Retab first.** Android's text is clang-formatted with 4 spaces, and libGTASA counts each of the original's tabs as
one column. `CTheScripts::AddScriptCheckpoint` (script9.cpp) scores 1 of 24 rows as Android's file has it, 17 with
`--retab 4`, and 24 of 24 once the case bodies also sit one tab deeper, two levels below their switch as the original
has them (r4g, colfit re-run 2026-11-26). With the indentation right, a one-column difference means a token. The
RenderWare SDK is indented with 4 spaces (RpClumpCreate's statements are at column 5), so don't retab RW code. Splice
PC's C function into Android's RWMBR .cpp: libGTASA compiled the SDK's sources as C++.

**Validation** (colk): aud62's calibrated switch comes out as `[lib 452] switch(pSkidmark->Type)  both 5, 23`, and
its controls reproduce aud62's r15c table (`switch (pSkidmark->Type)` gives `lib 23 != cand 24`). Android's own text
on seven byte-matching functions gives `same instructions` for each, so the pairing is exact. Written-out code where
libGTASA has a macro is flagged: RpClumpCreate with `rwObjectInitialize` written out as five stores prints
`MACRO? lib has ONE column (5) for this line's code (3 rows)`.

**What the columns can't show.** Check these before calling a form backed:

- **Bracket counts.** Columns pin where a bracket or a space sits, never how many pairs are there. A one-pair form
  padded with spaces fits the same rows as a nested one, and on a continuation line the count is free. Before calling
  a count column-backed, run a one-pair, whitespace-padded form through colfit (aud65, #4161,
  [11-26-0033 counts](2026-11-26-0033-libgtasas-columns-pin-a-brackets-position-never-a-count-so-fit-a-one-pair-whitespace-padded-form-before-calling-a-count-backed.md)).
- **A line-0 row's column.** It is left over from the row before it. Only the fact that the row is on line 0 is
  evidence (aud67).
- **An inlined call's own column.** r15c emits `DW_AT_call_line` but no call column, so colfit compares the callee's
  rows separately (`--inl`), relative to the callee's first row.
- **A folded constant `&&` operand.** It leaves no row, so a code-less leading operand is invisible.
- **Code-less lines and mixed whitespace.** Lines with no rows can't be paired, and a line indented with a tab plus
  spaces shifts every column on it.
- **r15c's bytes.** The code doesn't tell texts apart: Android's written-out CreateRoadsignAtomicA and the macro form
  both give `same instructions`, and only the rows differ (aud68).

The same tables gave the round more than spellings: operand lengths read off consecutive `&&` columns named a
different variable than Android's
([11-25-2255](2026-11-25-2255-a-call-result-forwarded-into-a-sum-can-be-the-leas-index-when-the-sums-other-operand-is-the-variable-it-assigns.md)),
an accessor's length showed member reads
([11-25-2256](2026-11-25-2256-a-matrixs-translation-read-through-its-members-numbers-them-where-gettranslate-doesnt-and-the-columns-tell-the-two-apart.md)),
an overload in libGTASA's inline list (`CPlaceable::SetPosition(float, float, float)`) showed the call's argument form,
and a run of declaration-less lines in a class's DWARF placed members mobile dropped
([11-26-0033 gap](2026-11-26-0033-a-run-of-declaration-less-lines-in-a-classs-dwarf-in-its-groups-order-is-where-mobile-dropped-members-and-pcs-copy-order-confirms-it.md)).
