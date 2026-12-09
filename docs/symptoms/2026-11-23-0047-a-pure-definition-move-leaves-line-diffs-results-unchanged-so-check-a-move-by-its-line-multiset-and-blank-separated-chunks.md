# A pure definition move leaves line-diff's results unchanged, so check a move by its line multiset and blank-separated chunks

Family: tools

**Symptom:** a pull request moves whole definitions within their files (Almamu's ord3, #3840, reordered nine files) and
a re-sweep has to say whether anything else changed with them: a comment left above the wrong function, a statement
lost, a line edited on the way.

**Try:** compare the text, not the rows. line-diff compiles each function's own text and rsw6's rewrite rows remap by
offset from the definition, so a move leaves every hunk, ratio, row table and inlined record the same relative to the
definition and line-diff can't see a slip. rsw8 (#3853, `~/.cache/gtasa-pc/fm/rsw8/kit/`) checked #3840 with the
multiset of each file's lines and its blank-line-separated chunks before and after: the same lines, the same chunks,
and every comment and directive still above the same code line. The one comment chunk with a new neighbour was the
`// CTaskComplexUseWaterCannon` banner, still above its constructor. A before/after sweep of all 848 functions that
compile on both sides (`mkx.py` writes the jobs, `cmpx.py` compares with line numbers relative to the definition)
agreed: no difference but 17 normaliser false alarms (other functions' helper line numbers). `mkp.py` pairs a
definition moved from a `.cpp` into a header (#3834's CPools::Save/Load into Pools.h).
