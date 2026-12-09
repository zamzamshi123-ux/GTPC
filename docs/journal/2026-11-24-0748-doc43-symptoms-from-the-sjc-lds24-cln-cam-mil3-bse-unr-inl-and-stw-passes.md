# 2026-11-24: symptoms from the sjc, lds24, cln, cam, mil3, bse, unr, inl and stw passes (doc43)

**Done:** I wrote up the rules from our sjc #4050, lds24 #4051, cln #4052, cam #4054, mil3 #4055, bse #4057, unr
#4058, inl #4063 and stw #4064, and aud43's coordination rule (no PR). Almamu's own passes (fmb's named const locals,
fmc, ord4, the link7 pad) aren't documented here, only linked where ours meet them. The branch started from main
fbe6616d7. inl's and stw's PRs merged during the pass, and origin/main acc58dfc6 is merged in.

I re-read every libGTASA row I cite with Android's `tools/lines.py --cols` (outputs in
`~/.cache/gtasa-pc/fm/doc43/lines/`), and every location list, constant and inlined call with doc38's `bvloc.py`.
Constructor decl lines and GenericGameStorage.h's inline decl lines came from the DWARF dump itself. Every line of ours
I cite was read on main. After the merge, doc41's `repoint2.py` moved every cite in the touched files from fbe6616d7
to acc58dfc6, with the libGTASA cites it flagged left alone by hand. The doc42-era cites it couldn't map (the copies cam
removed, and StandStill's `m_timer()` that mil3 dropped) are reworded.

Under the maintainer's 2026-11-24 "Readable is enough" ruling, the pad, inline and steering findings are written as
ways to remove an unreadable workaround, and the row and column findings as ways to read what the original wrote, not
as reasons to tag.

New files (all `2026-11-24-0731-`):

- [chained assignments and assignments in a test](../symptoms/2026-11-24-0731-a-stores-row-is-at-its-equals-so-stores-at-the-first-and-second-equals-of-one-line-are-a-chained-assignment-and-a-test-at-a-double-paren-with-its-store-on-that-line-is-an-assignment-inside-the-test.md)
  (order): sjc's store, test and increment rows, and statement-width column steps as layout.
- [pads count locals](../symptoms/2026-11-24-0731-cl-13-pads-of-unused-locals-count-locals-not-positions-so-n-used-locals-naming-values-the-code-already-computes-pay-them-anywhere-in-the-function.md)
  (locals): unr's used locals in place of a pad (Planes' ten), and aud43's open-PR check.
- [a float constant through a local](../symptoms/2026-11-24-0731-a-float-constant-passed-through-a-named-local-is-a-value-argument-to-cl-13s-inliner-so-it-can-keep-a-call-out-of-line-where-an-always-true-test-did.md)
  (calls): stw's #1208 payment and the steering tags one argument can't pay.
- [inline-home costs](../symptoms/2026-11-24-0731-an-inline-defined-after-its-class-costs-3-where-an-in-class-body-costs-2-and-an-include-move-pays-a-header-change-only-where-the-fragile-units-key-is-a-header-symbol.md)
  (tools): cam's +3 against +2 and the split-key include move, inl's include payment and #4061's blocked inlines.
- [header inlines and `.bss`](../symptoms/2026-11-24-0731-header-inlines-that-touch-a-files-statics-first-put-them-last-of-its-plain-globals-so-zero-initialise-the-ones-the-original-has-after-them-and-a-matching-exe-doesnt-prove-the-order.md)
  (data): inl's zero initialisers for GenericGameStorage.cpp, and unr's swapped same-size arrays under a matching exe.

Extended:

- 11-24-0551 (inlined constructors' call lines): bse's column rules and 147 constructors, mil3's member entries, the
  Flee leads, and Wander settled.
- 11-24-0257 (mem-initializer lists): mil3's pairing by member offset in byte-different splices (CColModel).
- 11-24-0257 (`!` against `== 0`): lds24's load-to-branch distance of 0, 1 or 5.
- 11-24-0257 (row pairs): lds24's operator-left-of-operand cases and WorkOutHeading's +10 statement prefix.
- 11-24-0257 (DWARF locals): cln's PLT `new` column and WalkRoundFire's `p`, lds24's constant `fShiftTweak`.
- 11-21-2238 (a one-column MIN is the macro): lds24's ReportCrimeNow MAX and its argument order from r15c's bytes.
- 11-23-1817 (a file-local header inline body): cam paid #3962 off.

**Learned:**

- unr's result says GenericGameStorage.h is in the precompiled header. It isn't: precompiled.h's comment leaves it out
  (its windows.h breaks MemoryMgr.h's MoveMemory), and that's why its inline bodies touch the statics first.
- #4058's title names #1153, #3014 and #2518, but its squash changed only Planes.cpp: fmb's #4056 paid the other four
  sites first, and the merge kept fmb's text (aud43). The pad file says so.
- mil3's "CAcquaintance row on the signature line" in CPed is an `addw r5, r4, #0x4ec` at 207:7, the member's
  address. The acquaintance copy itself is inlined from line 395.
- In lds24's AddAudioEvent, "before" is by column: the `*` at 639:68 is left of the argument's :84, though in code
  order the :84 add comes first. In WorkOutHeading, libGTASA's copy ends in a tail call, so there's no `}` row to read.
- sjc's `((` test column is `if((` in libGTASA's CheckForMissionStatsChanges: the compare is at :6, the inner `(`.
- The 11-23-1817 file's `Camera.h:780` had pointed at a member line since an earlier change. It now names the
  declaration's line.

**Next:** whatever our passes land after #4064.
