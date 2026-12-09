# 2026-11-27: evi, text evidence for the three stub-call FAKEMATCHes (#4255, #4262, #4269)

**Asked:** find text evidence, in libGTASA's DWARF and line table or in Android's text, for three calls written only because
a PC copy proves them: CDecisionMaker::ClearDecisions (#4255), CMousePointerStateHelper::Init (#4262) and the four
partner tasks' `m_taskType = GetTaskType();` (#4269).

**Done:**
- Dumped libGTASA's whole `.debug_info` for armv7 and arm64. All seven targets were checked for any DIE that refers to them
  (specification, abstract_origin, inlined_subroutine, call_site), and the two arches agree DIE for DIE. ClearDecisions has
  20 declarations and Init has 3, with nothing referring to either. The five partner GetTaskType are only their out-of-line
  virtual copies.
- **#4269, untagged here as a U note.** r15c gives an identical object for Android's TaskPartner.cpp with the constant
  and with `m_taskType = GetTaskType();`, armv7 and arm64 (code, rows with columns, DWARF). Both match libGTASA's four
  constructors. The qualified call is ruled out by libGTASA's copy order. cl 13 rejects the constant, so the unqualified call
  is the one plain form both binaries accept. That's the ruling of 2026-11-27 (#3403 7213026667) and CONTRIBUTING's U.
- **#4255 and #4262 are negative, and the tags stay.** r15c leaves no row and no DIE for a call to an empty inline, so
  libGTASA can show only room. LoadDecisionMaker has 3 row-less lines (3078-3080) after `char line[512];`, where Android's
  text has 1; differences of +1 and +2 lines are common in that unit. SetDefaultPreferences' controller case has 6
  (2667-2672) right ahead of SetUpAndDownInverted's call_line 2673. Neither function's Android text calls them.

**Learned:** docs/symptoms/2026-11-27-1738-*. Kit: `~/.cache/gtasa-pc/fm/evi/`.

**Next:** the Android side of #4269 (its constructors could read the same way) is an issue on gtasa-android-matching.
