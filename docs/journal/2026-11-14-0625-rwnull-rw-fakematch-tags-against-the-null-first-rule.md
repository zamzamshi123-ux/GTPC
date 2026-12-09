# 2026-11-14: RW FAKEMATCH tags and drafts against #2411's rules (rwnull)

**Done.** No new matches. FAKEMATCH #438 (_rwStreamInitialize's result set where it's declared, not in the default
case) is resolved: libGTASA's line table spaces the cases four lines apart and leaves the default only its RWERROR and
break before the switch's brace, a blank line and the return, which is the matching form. #2316 (811410) is narrowed:
libGTASA's rows back the braces and rule out `NULL != texture`, the textures are now NULL at their declarations as in
libGTASA, and only the `!= NULL` spelling is left without evidence. Notes on 805f40, 80f0d0 and 749f70.

**Learned.**
- The exe's whole RW range (740000-830000) has only three `lea reg, [esp+N]; test reg, reg` tests of a local's
  address, the ones #2411 matched, so the NULL-first rule has no other RW function to explain.
- The RWERROR-slot rule holds for every inline form tried (plain static, `__inline`, else chains, a result local,
  loops, blocks, nested helpers; all small): a helper's first block can share the caller's slot, later ones never;
  with no error in the caller none share. A single `RwError` at the helper's top shares, which RWERROR doesn't give.
- r15c gives a NULL-first test's load the right operand's column (symptom 0625), so columns can rule that spelling in
  or out.
- libGTASA's CameraSync has RwV3dScale/RwV3dIncrementScaled as macros (one column per invocation, lines 430/433), so
  FAKEMATCH #2291's macros are the right kind; their bracket count can't be read from the rows.

**Next.** 805f40 only with RxLockedPipeUnlock's body written in place (98); 80f0d0's line 530 at four columns deeper
than its neighbours; #2316's last 10 inline units.
