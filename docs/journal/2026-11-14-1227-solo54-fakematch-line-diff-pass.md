# 2026-11-14: solo54, line-diff.py over every FAKEMATCH-tagged matched function (first pull request)

**Done**
- Ran `tools/line-diff.py --fakematch -j 8 --json` on fresh main, then `tools/line-diff-fixup.py --failing` on the
  ones that didn't compile in Android's file. 124 matched game functions were selected. 110 were compared: 84 compiled
  as they are and 26 through the fixup. Of the 14 left, 9 have no definition in Android (replay.cpp's six,
  DrawPlayerInfo, GetTexturePoolsMemoryUsed, diPadInit), 1 has no symbol for Android's definition (DrawHelpText), and 4
  still don't compile after the fixup (CPad::GetWeapon, CRadar::DrawEntityBlip, CHud::DrawCrossHairs, CFont::ParseToken:
  out-of-line definitions Android's classes declare otherwise). 8 of the 110 are the pads, Camera.cpp's pinned
  functions, or overloads picked up through a sibling's tag (5f32d0, 5f6110, 6f86a0, whose tags are in comments about
  history), so 102 functions with a live tag were compared.
- Ranked them by real hunks (not spacing, `kw`, `wrap`, `hdr`, same-count `col`) within a few lines of a tag: 64 have
  none, 15 one, 11 two, 3 three, 2 four, 3 six, 2 seven, 1 fourteen and 1 nineteen. The high counts are pairing
  failures, not text: `orig` lines with no line of ours in mobile-only or merged code (StoreShadowForPedObject's
  562-582, DoTrainGenerationAndRemoval's 1796-1825, FindSplinePathPositionFloat's 299-311). Same-count `col` and the
  `shift`s ruled out as spacing hide the useful hunks, though: a `shift` the length of a declaration on the tagged line
  is the strongest one (CTrailer::ProcessAI below).
- Read each tag's issue first. Most were read against the DWARF already (solo9, solo12, solo13, solo18, solo36): the
  scan agrees with them everywhere it reaches, and a tag that shows no hunk is mostly a count or order workaround
  (unused locals, brackets, a dead store) that leaves no row either way.
- **#2396, two tags off:**
  - 442060 `CGameLogic::RestorePlayerStuffDuringResurrection`: the original's 1150 is
    `pPlayerPed->m_fCurrentHeading = DEGTORAD(NewHeading);` (the store at 32, the multiply and the divide both at 34,
    a macro's one column) and 1151 `pPlayerPed->m_fDesiredHeading = pPlayerPed->m_fCurrentHeading;` (a store only).
    With gamelogic.cpp's own `#define DEGTORAD(x) ((x) * PI / 180.0f)`, as eight other files have, it matches; cl folds
    `x * PI / 180.0f` into the original's one `fmul` by 0.0174533. Three `DEGTORAD(NewHeading)`s are 225 bytes off.
  - 6cf590 `CTrailer::ProcessAI`: the original's 324 has the subtraction at 17, the `-=` of
    `fHeadingDiff -= fThisHeading;`, and SetSteerAngle inlined at 325. That form matches without `fSteer`. Also
    Android's `STATUS_TRAILER` for our `10` (the column of the `&&` after it says the name is there).
  - 6f4040 `CDoor::Process` keeps its `fAngle`: the original's 163 is Android's `m_fAngle += m_fAngVel;` (the `+=` and
    the load at Android's columns), and every form with it is 204-208 bytes off (cl stores the member with `fstp` and
    reloads it, where the original keeps it on the x87 stack). The two range tests are now the original's
    `(bPosOpenRotation && a > b) || (!bPosOpenRotation && a < b)`, in place of our ternary: 173's columns are the `(`
    at 5 and the `&&` at 23, which `(bPosOpenRotation &&` gives and Android's `(!bPosOpenRotation &&` doesn't. It
    matches either way. `bPosOpenRotation` is declared on 168 and assigned by a statement on 169 (`m_fClosedAngle >
    m_fOpenAngle`'s columns), but that as an if/else is 6 bytes off, so its initialiser stays.

**Learned**
- docs/symptoms/2026-11-14-1227: a local the DWARF lacks can be a compound assignment on a variable it has, or a
  member read back; the `shift` hunk's character count says which.

**Next**
- The other tags, closest first (the next pull requests).
