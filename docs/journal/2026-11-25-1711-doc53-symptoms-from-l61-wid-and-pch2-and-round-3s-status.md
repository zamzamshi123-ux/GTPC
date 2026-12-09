# 2026-11-25: doc53, symptoms from l61, wid and pch2, and round 3's status

**Done.** A docs pass over the round-3 results merged since doc52 (#4142): l61 (#4143) with aud61's audit, wid
(#4144) with aud61's audit, pch2's per-unit list, sum3's status on #3296, and unr2's unroller result for #2732 (PR to
come). Three new files (`docs/symptoms/2026-11-25-1706-*` and `-1722-*`) and touch-ups to five:

- wid (tools): a unit whose keys sit in two groups has a two-dimensional count map. Stats' 55a780 has
  StatsDisplayList.h's eight lists, then 48 literals, and a literal-only shift of -21 opens ±3 or ±4 where the uniform
  room was -1..+0. Headers read between the groups and the include position of the earlier group are levers that move
  one group only, priced with il-dump (costs are irregular mod 64: Pad.h is 640 in Stats' late stream).
- wid (tools): a DWARF-only declaration nothing defines can be left out to widen a room, as well as put in to pay for
  a move. Seven went (font.h's two from pay and pay2, FileLoader.h's five from dod3), with the readers per header
  deciding which.
- unr2 (loops): a float loop with as many indirect loads as stores stays rolled, so CSkidmarks::Render's bound read
  through the pointer (`Point == pSkidmark->NumPoints`, which libGTASA's columns fit) replaces #2732's indexed U store.
  The file also makes the invariant-store veto exact (any named local in the address chain breaks it; a pointer
  stepped in the `for` header counts) and says where a walking pointer's bias comes from (statement order, the later
  candidate wins a tie).
- The rooms file (11-24-1647) gets a table for main 2f180b294 against 690b6c7ab (#4144). aud61's cwprobe on
  690b6c7ab matched wid's exactly. No unit is at 0 on either side now, and Camera's gHCM is still 8 against 51a740's
  floor of 7.
- l61's files, written by doc52 from a result marked "PR to come", now describe #4143 as landed:
  - the stand-in file names the landed lines and the matched row, and says `try-func.py --symbol ... --accept` writes
    the same row (aud61), where it had said the tools don't make that edit;
  - it adds wid's search for Camera room: none backed from outside Camera.cpp, so CShadows (Main.cpp:55-57) stays
    count-blocked, #4061's one tag left;
  - the scheduler-pair file now says EulerToQuat's eight product brackets are the original's text. libGTASA's columns
    at its BoneNode.cpp:547-550 fit them exactly, and Android's text has none (aud61);
  - the Android-declaration file's macro paragraph names the written-out forms. libGTASA's stdkey_hanim.cpp:186 shows a
    macro call at one column.
- pch2: the seventeen-units file (11-25-0139) gets the re-measured list of 16 (credits.cpp is 0 since #4131): 146 to
  109 out of place with the data unchanged, the three candidates left off and why, the maintainer's pchm2 ruling that
  it is evidence and not a build change, and two kit gotchas. pch2's rule (a `.bss` that needs a header precompiled
  rules that header's precompiled text out for any inline the original called out of line) was already written up by
  doc52 in the recursive-caller file, and the 0139 file now links to it.
- sum3 posted round 3's status on #3296
  ([comment 7167798617](https://github.com/Almamu/gtasa-pc-matching/issues/3296#issuecomment-7167798617)): a table for
  the 35 open FAKEMATCH issues and the four it closed. 4 closed, 1 reopened (#2167), 2 partly fixed (#2781, #4061), 26
  proved blocked, 4 with a mechanism but no form (#2751, #3258, #3039, #2864) and 2 not in the round (#2732, #2892).
  It also gives 14 models with their docs, three corrections and two decisions for the maintainer: the per-unit
  precompiled-header setting, and whether the 26 proved-blocked issues stay open as debt or close with their model.
  It was posted while l61 and wid were still running. Both have landed since (#4143, #4144).

**Not written.** tpr's rule, re-check a written-out inline whenever its unit's definition order changes, landed with
tpr's own #4145 (merged while this was written), in the waiting-inline file's "Since undone" paragraph
([11-25-0139](../symptoms/2026-11-25-0139-a-caller-held-by-a-waiting-in-class-inline-comes-out-in-place-when-the-inlines-body-is-written-out-at-the-call.md)).
After #4140's reorder, CreateSubTask's libGTASA form gives the same bytes and the same `link7.py --compare` output (130
of 11735), so it isn't repeated here.

**Learned.** An audit can turn a payment into evidence: l61's brackets were read as a scheduler count, and libGTASA's
columns show they're the original's text. A result marked "PR to come" needs a second pass once the PR lands. aud61
corrected the matched-row step, and wid's search settled the CShadows lead. A unit with two key groups needs both axes
measured before anyone calls it out of room.

**Next.** unr2's PR for #2732 wasn't open yet: once it lands, the loops file's "PR to come" needs its number.
CShadows needs Camera's gHCM at 9 or more. The one lead is wid's +2 backed addition to the precompiled
header, measured together with CShadows' -2, since the two move Camera's keys differently. The per-unit
precompiled-header list and the open-or-close question for the 26 proved-blocked issues are the maintainer's (#3750,
#3296).
