# After a wave of merges a re-sweep mostly finds what earlier fixes left behind, and rsw's delta missed csweep's dead stores

Family: tools

**Symptom:** a day's worth of FAKEMATCH cleanups has merged and you re-run the five comparisons (line-diff, inlined
calls, argument order, locals and scopes, dead stores) on current main, keyed against every earlier output
([11-20-0717](2026-11-20-0717-one-splice-compile-serves-all-four-dwarf-sweeps-and-a-re-sweep-keys-its-deltas-on-libgtasas-lines.md)),
expecting either nothing new or kit gains.

**Try:** expect the new items in the functions the merges changed, and read them as residues. rsw2 (#3624, kit in
`fm/rsw2/kit/`) re-swept 9,176 `.cpp` functions and 1,040 header inlines: no new inlined-call, argument-order or
dead-store items, 42 new locals and scopes items in 24 functions, and every one of those sat in a function a merge had
changed that day (lps3 #3566, lnm #3570, v4r #3579, dat7 #3589, aud6 #3590, lds2 #3598, crJ #3596, ...). An earlier fix
had turned a scope item into a location or block item that the earlier subtraction couldn't see. Four were landed the
same bytes, among them CalcTotalTime's swapped counters
([11-20-2158](2026-11-20-2158-two-loop-counters-location-lists-say-which-loop-each-one-drives.md)) and
`CTaskComplexFacial::ControlSubTask`'s DWARF types (`bool8 createNewFacial` gives `=1 =0` where `bool` gave a constant
location). Line-diff's 320 new hunks were noise: 318 inlined-header row counts whose keys cic's lower-casing wrapper had
changed, one PC-only replay test, one header constructor.

Check the delta's sources too. rsw's `delta.py` read earlier dead stores only from `fm/dst/`, so the csweep runs' own
`*/dst.jsonl` (rsw, p3d, p3e) never counted as earlier, and the "new dead store" counts reported since were inflated.
rsw2's `delta2.py` reads every `*/dst.jsonl`. rsw2 also found `rewrite5.txt` had drifted: nine functions' line numbers
pointed at the wrong place after merges (443f80, 464fe0, 49ae70, ...), costing nine comparisons until re-pointed.

**Saturated (rsw3, #3680, on 4820e358d):** the third full re-sweep, with dmp's dump passes, found almost nothing new.
Line-diff had 11 hunks in 6 functions, argument order 3 items in 2 functions, locals and scopes 4 items in 3, and
dmp's declaration splits 6, with no new inlined-call or dead-store items. Every new item sat in a function a merge since
rsw2/dmp had changed, and none was newly comparable. Most were register-allocation or spacing residues of those
merges' fixes (6 of the 7 DWARF items in functions ptr, lds5, lds6, typ or nst2 had edited). One landed:
`RsGetPresetViewDescription`'s flat early return (skeleton.cpp, 64 of 64 bytes in an r15c splice). Between merge
waves, the comparisons give back only what the last wave left, so re-sweep after a wave, not between them.

The rewrite table had drifted again: `rewrite5.txt` pointed at the wrong line on 32 of its 91 rows. rsw3's
`kit/remap.py BASE IN OUT` re-points each row's line number through the hunks of `git diff -U0 BASE HEAD`, and checks
that the row's old text is on the mapped line (`rewrite6.txt`: 91 re-pointed, 0 unmapped). Header ranges need both ends
mapped the same way
([11-21-0714](2026-11-21-0714-a-one-line-inline-just-above-a-header-function-fools-a-brace-balance-end-search-so-map-both-ends-through-the-diff.md)).
`ldelta2.py`'s halves must be run one at a time: with `HALVES="ae fw h"` the header half's error records overwrite
the .cpp halves' (one record per address).

**Two more checks per merged change (rsw11, #3940).** The per-PR re-sweeps compare each changed function before and
after its commit (`~/.cache/gtasa-pc/fm/rsw11/kit/`, `chg.py`: 130 pairs over 17 commits). rsw11 added `rowset.py`,
which lists, before and after, the lines that carry rows: our row lines that line-diff maps to no libGTASA line, and
libGTASA row lines that no line of ours maps to. A count that rises flags a spelling that adds or loses a row the hunk
counts can miss. It flagged only Almamu's #3916 Pad write-outs (one more unmapped libGTASA line each in
ConversationYes/NoJustDown and CycleCameraModeDownJustDown), which rest on PC LINK evidence. rsw11 also listed icl's
miss and extra records, which `sum.py` doesn't count. That's how it found the GetRwObject record that gvm's member
spelling had left unpaired in script10's command
([11-23-1237](2026-11-23-1237-a-getter-against-a-member-read-is-settled-by-a-main-file-row-at-the-members-load-column-not-by-a-missing-inlined-record.md)).
`cover.py` lists diff hunks outside every changed function, so moves of macros, comments and declarations aren't
mistaken for function changes. A residual that a rename exposes is read in
[11-23-1015](2026-11-23-1015-declare-locals-in-the-order-and-place-libgtasas-decl-lines-and-scopes-show-not-in-the-die-order-of-a-one-line-declaration.md)'s
last paragraphs.
