# 2026-11-14: solo19, notes on three close drafts that stay drafts

**Done:** after #2391, worked `IsEnvirinmentMappingSupprted` (5d8980, 4 bytes), `Resolutions` (745920) and
`MainWndProc`'s WM_MOUSEMOVE (747eb0) with this week's levers, and left notes. 5d8980's movzx folds through 17 more
spellings (the reused flag, struct members, inlines with UInt8 or bool8 in either direction, casts, `?:`). For 745920 a
scratch file (`logging-cl.py /FAs` on many small functions at once, much faster than try-func per form) shows cl 13
keeps the dword load and `and` only when the masked value also has an int use, which this function doesn't have.
747eb0's x and y through 16-bit locals give the same bytes.

**Learned:** the original's files mix tab and four-space indentation, so a column only gives a depth once a
neighbouring line's indentation is checked (symptom 2026-11-14-0429). The logging C2 stops with an internal compiler
error on some small loop functions in a scratch file (a `for` with `continue` and calls in both arms), so that file's
forms couldn't be compared; try-func's compiler took the same forms in the game file.

**Next:** the other close drafts are counts (6997e0, 6feda0, 723750's dot products, 5ea220's z product) or block
layout with no source form found (455000, 5ef710, 5618d0), as their comments say.
