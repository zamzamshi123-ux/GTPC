# 2026-11-22: symptoms from the tyc, erf2, pay13, nol6 and aud23 passes (doc25)

**Done:** wrote up the rules from tyc #3809, erf2 #3811, pay13 #3812, nol6 #3814 and aud23 #3816 that no symptoms
file had, on origin/main 65ee6d95f (all five merged, and crX #3810 and crZ #3815, which wrote their own files and are
left to them). Claims were checked against that tree, the passes' result files and PR bodies, aud23's fork notes,
and libGTASA's DWARF and rows (nol5's `dw.pickle` and `rows.pickle`, read with doc24's `tree.py`):
SitInChair::ProcessPed's rows 1167:7/1170:8 and 1207:7/1209:8 and its blocks (pInteriorGroup 1211, 1215-1217 from
0x52a12e); CalculateTrianglePlanes' one function-scope `pLink` (969) and row 976:21; GetDefault*Model's located
`level` DIEs (5201, 5340, ...) with the inlined zones.h:169 rows; the PC SDK's `Automatically derived from` lines for
the six RWMBR headers in rwcore.h, rwplcore.h and rpworld.h; and aud23's two r15c getter compiles (`fm/aud23/paren`:
rows at the member's column, 25 for `return (m_B)` and 22 for `return &m_P`). nol6's count, 59 constant locals in 36
files, was recounted from #3814's diff (its first commit's message says 52 in 37).

New files:

- locals: [Android's RWMBR RenderWare includes are mobile's source build, so they're no backed count payment for PC](../symptoms/2026-11-22-1527-androids-rwmbr-renderware-includes-are-mobiles-source-build-so-theyre-no-backed-count-payment-for-pc.md)
  (pay13's +94 and aud23's correction together);
- locals: [a DWARF local with a constant our text lacks entirely is byte-neutral almost always; sort a scan's hits by Android's use count](../symptoms/2026-11-22-1543-a-dwarf-local-with-a-constant-that-our-text-lacks-entirely-is-byte-neutral-almost-always-so-sort-a-scans-hits-by-androids-use-count.md)
  (nol6's scan, 59 of 60, m_fSpread the exception);
- locals: [a located DWARF local holding a call result our text indexes with directly is a named copy PC folded](../symptoms/2026-11-22-1543-a-located-dwarf-local-holding-a-call-result-our-text-indexes-with-directly-is-a-named-copy-pc-folded.md)
  (streaming's `level`).

Extended rather than duplicated:

- 11-22-1330 (pair by declaration line): tyc's fallback order with its counts, the five ambiguous locals, loc's five
  wrong order picks, SetBreakInfo's `triId` kept under #2012, and the platform-type and mobile-form differences;
- 11-20-1531 (an if's last test row): erf2's `&&` split into nested ifs, by the second operand's own row one tab
  deeper;
- 11-20-1531 (locals one block below a tested pointer): `if (p == NULL) return false; rest` against `if (p) { rest }`
  when the rest falls through to the same return, set against 11-22-1124's FollowLeaderAnyMeans, whose body returns on
  its own;
- 11-20-2155 (function-scope local = flat early return): CalculateTrianglePlanes' declaration before both arms,
  checking scan.py's hits by the body rows' columns, and erf2's two leads;
- 11-20-1317 (Camera binds): pay13's Frontend.h splits (`_pad9c` +3 landed; `_pad09` +4 and `ChangeLanguage` +2 not)
  and autopilot.h's `_pad52` binding on PedGroup;
- 11-22-1124 (a header inline's local costs a symbol): how lds12's two locals landed, and on what;
- 11-22-1156 (float getter brackets): aud23's column test, which says the row follows the member's name;
- 11-21-1657 (an unused local's constant is its initialiser): a pointer to nol6's scan.

**Learned:** erf2's `break; else` and its LLVM-dropped-block false positives were already in doc24's extensions of
11-20-1528 and 11-20-2155, so only the check by body-row columns was added. aud23's getter rule was already in
11-22-1156 (aud23 wrote it there), and only the column test's detail was missing. The braced-body rule needs a
condition 11-14-0233 doesn't state: it gave the same bytes in SitInChair because both paths reach one `return false`,
and 11-22-1124 shows it costing bytes where the body returns by itself. aud23 cited the tag for the RWMBR pad
as "#3418"; #3418 is the closed CreateSubTask-default issue, so the new file asks for a FAKEMATCH tag without naming
an issue.

**Decided:** pay13's payment and aud23's correction went in one file, so the payment can't be read without its
status. The Frontend.h split costs went into the Camera-binds file rather than a new one, as they're its rule for
one more header.

**Next:** blk2 holds Init_overlay.cpp's RWMBR includes (a FAKEMATCH tag or a backed payment; Init_overlay's room
-19..+29 rests on it). nol6's leads: 509 located and 291 no-location missing items (370 with an Android declaration
used at most three times, like `level`), 86 constant items Android uses more than once, and the fragile units' 24.
erf2's leads GetCameraAvoidVehicle (63a690) and UseMobilePhone::MakeAbortable (634930).
