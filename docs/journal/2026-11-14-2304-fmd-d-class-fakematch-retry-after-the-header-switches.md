# 2026-11-14: fmD, the D-class FAKEMATCH issues retried after the header switches

**Done**
- Retried the plain form (Android's text) of the D-class issues from #2487's triage on baa701692, after CMaths::Min/Max's
  if/else (#2435), CVector form A (#2465/#2473) and CPlaceable::GetPosition's if/return (#2520), CVector/CPlaceable users
  first: #454, #798, #1153, #1162, #1163, #1164, #1328 (42f3c0), #1689, #1691 (6daf00, 6dd130), #1985, #2012, #2038,
  #2101, #2104, #2116, #2149, #2151, #2165, #2182, #2206, #2237, #2244, #2269, #2302, #2303, #2331, #2335, #2344, #2351,
  #2403. Skipped: issues with a claim or reply in the last 6 hours (#628, #1766, #2103, #2264, #2371, #2155 via #2345 on
  the same function, #2518), and Camera.cpp, PlayerPed.cpp and TaskPlayer.cpp, whose source #2522 changes.
- None matches in its plain form; none closes. Each issue has a comment with what its plain form gives now.
- #1985 narrowed: CAutomobile::ProcessSuspension (6afb10) gets Android's `bool bRealWheel = true;` (the DWARF's local at
  11352, which ours had dropped) and `GetMatrix().GetForward()` in fForwardSpeed (ours read `m_pMat`). The two only match
  together; the unbracketed DotProduct helper for the roll test is still the tag.

**Learned**
- Moved by the switches, but not fixed:
  - #454: Android's text is 4 bytes off in each function (it was 8). MagnitudeSqr's and Magnitude2D's sums now match, and
    only the loop DotProduct's y term loads its operands the other way round. Unused-int counts 0-47 don't fix it. Inlining
    the sum into the `if` (dropping the DWARF's `const float f`, and Android's `dot`) matches both functions, so the
    original has one paren node fewer round the loop's sum, or the same thing done another way.
  - #1689: Android's text (no nRand, no pads) is now off only by the narrowing (`test al,3` for `and eax,3; test al,al`).
    The four pads now only pay for nRand's symbol (4-6 mod 8 with nRand). The DWARF has no local there.
  - #2302: without the six bracket pairs, only one load is scheduled differently (2 instructions).
- Unchanged in kind: count tags #1153 (3, 11, 27, 35), #1328 (3), #2101 (20-24), #2351 (9 or more), and #2104 (no count
  of ints alone); the commute ties #1162, #1164, #2038, #2116, #2182, #2335; and the larger ones.
- A whole-function variant batch (helpers/gp3b/bt.py, about 3 s a variant) plus an unused-int screen is a quick way to
  re-measure a tag after a header change: build/fmD/v*.py and scr.py in the fmD worktree.

**Next**
- #454: find what makes the loop's `const float f = DotProduct(...) + ds[i]` lose a node in the original (both functions
  show it, so the cause is shared, probably in a header).
- #1689: a spelling of the `& 3` test that narrows without adding a symbol.
