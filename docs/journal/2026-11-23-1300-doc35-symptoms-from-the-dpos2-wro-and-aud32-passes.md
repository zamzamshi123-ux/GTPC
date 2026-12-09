# 2026-11-23: symptoms from the dpos2, wro and aud32 passes (doc35)

**Done:** I wrote up the rules from dpos2 #3929, wro #3931 (with its update after review) and aud32 #3932 that no
symptoms file had yet. I re-read every libGTASA row I cite with `tools/lines.py --cols` in ../gtasa-android, every
DWARF line and location list with `llvm-dwarfdump`, and every inlined record in icl's `lib-tree.json`. Our own lines
are cited as they are on main a1010e708, which I merged in after writing (#3933-#3940 landed meanwhile).

New files, both in calls:

- [11-23-1237, a getter against a member read is settled by a main-file row at the member's load column](../symptoms/2026-11-23-1237-a-getter-against-a-member-read-is-settled-by-a-main-file-row-at-the-members-load-column-not-by-a-missing-inlined-record.md).
  This holds wro's update: PhonePickUpCB 59:56/62:57, CBoat::Render's switch 595:9 against the skimmer test's
  Entity.h:239:40 load with its record at 577, and the coast-guard test, whose 694:2/694:9 make it a one-case switch
  (aud33, #3941; wro had read it as undetermined). It also
  covers CSE (a pure getter's missing record proves nothing, a store's does: ProcessEntityCollision 4055).
- [11-23-1237, an icl miss or extra record is a helper call against a written-out body only where the texts differ](../symptoms/2026-11-23-1237-an-icl-miss-or-extra-record-is-a-helper-call-against-a-written-out-body-only-where-the-two-texts-differ-at-the-mapped-line-and-cl-13-gave-both-the-same-bytes-at-eleven-sites.md).
  This holds wro's triage: 458 records read by hand, four functions landed (records 119/120/122, 2694, 838 and 1902),
  and the table of the 11 byte-neutral swaps.

Extended rather than duplicated:

- 11-23-1015 (ren's pairing file). Its four checks didn't catch Slerp's swapped weights, so I added aud32's
  correction. fAlpha is D0 over [450850,4508a0) and multiplies quatEnd at 278:36. fBeta is D1 and multiplies
  quatStart at 278:13. The 278 columns fit only the right names. I also added EditCodesForControls' `Key`, which goes
  ahead of the store (DIE 4461, row 4462:13), and dpos2's ControlSubTask d2/diff2 swap (D2/D0, 336:59, 341). The
  located-DIE rule from dpos2 was already there, from doc34's update.
- 11-23-1015 (dpos's declare-locals file) got dpos2's round 2. Its 12 moves that left every value in place kept their
  bytes, and DrawCircleAtNearClip's one-column row 969:16 sits on the `=`. Three initialiser moves cost bytes (256, 68
  and 6) and were tagged #3818. The file also got aud32's BestDist rule: the constant range starts at 5e1bd6 (+0x8a)
  and at 5dfc48 (+0xc8), right after a call and a sum, so the two #3818 tags became notes. rck's (#3935)
  DoTailLightEffect is the same rule. `colR` starts at 591006 (+0x1f2), after the inlined Sqrt, so the 68-byte tag is
  gone as well. aud32's two leads went in as landed by rck.
- 11-19-2311 (records name the helper) got a paragraph saying a pure getter's missing record needs the columns.
  11-22-2235 (icl's kit), 11-21-1958 (plain reorders) and 11-20-0306 (constant range after the declarations) each got
  a few lines that link the new text.

**Learned:** wro's result file gives PhonePickUpCB's rows as 31:56/34:57 and CBoat::Render's as 26:9. Those numbers
count from the function's first line. The absolute rows are 59:56, 62:57 and 595:9. Convert before citing anything from
a splice report. Two of wro's three leads already had RV notes measuring the call form: DoCheats at cheat.cpp:866 and
EditCodesForControls at Pad.cpp:1812. Only CreateFirstSubTask's record at 1501 is still open. Main moved by six PRs
while I wrote (eight by the end), and four of them touched what I'd written. fmp (#3936) added a file on accessors that
CSE leaves without a record, so the getter file links it rather than restating it. rck (#3935) removed the
DoTailLightEffect tag and landed aud32's leads, and WaterLevel.cpp's tag moved to :2016 (ord5, #3937). gvm (#3933) found
getter swaps that aren't byte-neutral. So re-read main's new docs and diffs before pushing, not only the cited lines.

aud33 (#3941) reviewed my drafts before the PR. It caught the coast-guard reading, which I had copied from wro's update.
The compare sits at the keyword (694:2) as the switch's does at 595:2, where the skimmer `if` has it at 577:5. It also
caught two cites that doc34 had left stale, Slerp's declaration (Quaternion.cpp:65 since #3932) and AllocateChannels'
(AudioEngineInit_overlay.cpp:41 since #3929). Check a "both spellings give the same row" claim against the compare's
column too, not only the load's.

**Decided:** I put the getter-against-member rule in a file of its own and only linked it from 11-19-2311. That file's
"no record means a direct read" bullet is what the rule qualifies, so a reader who lands there needs the warning.
I put BestDist in the declare-locals file, where the initialiser questions are, and linked it from 11-20-0306.

**Next:** DropEntity's `m_vecMoveSpeed = CVector(0, 0, 0)` against three member stores, and CreateFirstSubTask's
GetWantedLevel (tagged, count-fragile). rck's and gvm's own rules (a chained assignment's DIE order,
DW_AT_accessibility) are left for the next docs pass.
