# fml4: FAKEMATCH tags read through the logging compiler (bottom of fmlogB)

Went through fmlogB.tsv from the bottom (446 up to 741) until fml2's claims (765). For each one, logged the function with
and without the workaround and looked for the decision it flips.

- #446 RxPipelineExecute (VC6): the allocator log shows `exitCode` as a live range only when the store uses it. VC6
  tests a call result used once with `test eax, eax`, so the original's `cmp eax, edi` needs a second reference, and this
  store is the only one that leaves no other code. The tag is dropped.
- #496 _rwSListToArray (VC6): the second `cpNew = NULL` is a definition of cpNew in that block (allocator `uses ... refs=2`,
  one more ref for the 0 constant), which is the second `xor edi, edi`. The tag is dropped.
- #524 FurnishBedroom and #646 PreloadMissionAudio: inline weights. Range checks add the level of test (symptom 1218).
- #586 CDoor::Process: the angle sum's operands are reads through C2 address temporaries ranked `(n mod 4)*4000h+8`. bStill
  moved &m_fAngVel's from tv596 to tv597. Android's arms with each product bracketed do the same. Matches.
- #628 SetClump: shown impossible for a plain sum (the numbering puts &w3 ahead of &w2 whenever &w1 beats &w2). Left.
- #675 CdStreamThread: the second indexing is a common subexpression (symptom 1218). Untagged.
- #687 CustomPipeRenderCB item 1: the frame log's list and lifetimes are identical with or without the `atomic` copy. Only
  whether tv284 may take `object`'s argument slot changes, which is the rule `frame-model.py` hasn't worked out yet. The copy
  is the SDK callbacks' own idiom, so it's untagged. Items 2 and 4 are left.
- #741 SetupHousePeds: the flag's test is threaded away (`retarget known`), and the inline needs the call outside the
  gang tests. Untagged.

Skipped: #457 (static helpers), #470 (front-end folding of `-X / Y`, nothing in the back-end logs), #533 (EH flags), #563
(VC6 copies with no Android source), #614 (an alpha statement folded away, form unknown), #702 (already analysed with the
logging compiler).
