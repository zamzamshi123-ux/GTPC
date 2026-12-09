# 2026-11-22: #3751 (pcb) the bank and track loaders as AEPCBankLoader.cpp and AEPCTrackLoader.cpp

**Done:** AEBankLoader.cpp and AEMP3BankLoader.cpp are now AEPCBankLoader.cpp and AEPCTrackLoader.cpp, as the
maintainer approved after inl3's evidence
([symptom](../symptoms/2026-11-22-0700-the-bank-loader-object-sorts-where-aepcbankloader-cpp-would-not-where-aebankloader-cpp-would.md)).
- AEPCBankLoader.cpp has all 21 CAEBankLoader and CAEMP3BankLoader functions in address order. cl 13 emits them in the
  original's order (4dfb10 to 4e08f0), with Initialise held back to last as the original has it. `reorder.py` finds 0
  of 21 out of place. The file doesn't include Camera.h, as the bank object has no header constant.
- AEPCTrackLoader.cpp has CAETrackLoader, with Camera.h and handlingMgr.h for its initialisers.
- The class names stay Android's (CAETrackLoader keeps this tree's name). A comment at the top of each file cites
  libGTASA's code-less PC units. The headers are unchanged.
- The matched, data, label and alias rows, and functions.csv's file column, moved to the new names. link7.py orders
  objects by the original's addresses, so no list of units needed a change.

LoadSoundBank's loop over the 50 bank requests is now a `while`, and so is LoadSound's. With GetBankLookup's
definition in the same file, a `for` there lets cl inline it (`weighted=56` against `inlT=74`), where the original calls
4e01b0. The `while` and a `do`/`while` both keep the call. The old `for` and four variants of it inlined it: nested `if`s, a
pointer local, the first test split into two, and `!m_bInitialised` merged into the first test. The loop is PC-only, so
the comment is a plain note (classes T and P1) and needs no FAKEMATCH
([symptom](../symptoms/2026-11-22-0512-a-for-loop-ahead-of-a-call-can-make-it-inline-where-the-same-loop-as-a-while-keeps-the-call.md)).

`link7.py --compare` on main 7da0de65e, before and after:
- COMDATs from another object: 138 to 127;
- .text objects laid out as the original's: 652 to 653 of 879. .rdata stayed at 259 of 346 and .data at 241 of 351;
- functions out of place: 897 of 11812 before and after.

Every gate passed.

**Learned:** AEPCTrackLoader.cpp keeps 1 of its 8 functions out of place: ReadTrackHeader comes out last. It waits for
CAEDataStream's scalar deleting destructor, which its `delete stream` instantiates. With that delete taken out, it
comes out in its place. The original takes that copy from AEDataStream.cpp (4dc550), an earlier object, so this is an
inline-copy question (kind 2), not an order one. It isn't settled.
