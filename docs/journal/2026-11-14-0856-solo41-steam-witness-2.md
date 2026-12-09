# 2026-11-14: solo41, Steam's build as a second witness, the drafts past 250

**Done**
- Took over from solo37 the nine rewritten drafts with `certain` Steam pairs: 557530, 52fe10, 45f380, 6513a0, 604500,
  457410, 614720, 612f90 and 68dc60. Counted VC10 against Steam again with stack offsets masked as well (solo37's
  seqdiff.py with `[ebp/esp +- N]` normalised), which leaves 62, 258, 260, 169, 262, 357, 525, 21 and 43.
- **52fe10** `GetControllerSettingTextKeyBoard` now **matches**. VC10 showed Steam testing the key with `test; js` and
  `cmp 0FFh; jg` and keeping AsciiText[0] in the frame, as 1.0 does, where both compilers folded the draft's
  `Key >= 0 && Key <= 255` into one `ja`. The DWARF has no Key local: written with the accessor at each use, cl 13 gives
  1.0's bytes and VC10 gives Steam's, but for ConfigurationForAction's offset (0xb78 in Steam's class, 0xb70 here), so
  it's `matching`, not dual. With memset it matched only under `/DNONMATCHING` (the draft-only header declarations move
  the parameters' symbol numbers: 3-5, 10, 20, 30, 40, 50, 52, 54 and 56 declarations ahead
  match, 0-2, 6, 8, 58 and 60 don't). The
  DWARF's `int i` zeroing loop, which Android's text has, gives the bytes with none. New symptom 2026-11-14-0856-a-local-*.
- **557530** `CRope::Update`: one difference is VC10 calling CMaths::Max out of line where Steam inlines it; with
  Maths.h's Min/Max as an if and two returns VC10 inlines it (62 to 33). That's solo38's header change, so I only
  measured it (symptom 2026-11-14-0856-vc10-*). The rest is the Magnitude bracket, a loop alignment and three
  x-member-only operand orders (numbering).
- **614720** `AddToPopulation`: Steam inlines PlaceCouple as 1.0 does; both our compilers need __forceinline for it
  (VC10 525 to 330, cl 13 1058 to 401 masked instructions), plain `inline` does nothing. Not kept: 1.0 has an
  out-of-line copy nothing calls. bMorePedsNeeded is now set in an `if`, as both exes store it (1058 to 1055).
- **45f380** replay: Steam and 1.0 save each placement new's shifted argument for the unwind funclet, where VC10
  re-derives it from pPacket, so the original's argument wasn't a plain expression. A VehicleIndex local makes VC10
  save the unshifted index instead (worse). Notes only.
- **604500**: Steam keeps the two compares of the missing fHitSpeed test with nothing reading their flags; VC10 drops
  an empty-bodied `if` whole, so the body held something that compiled to nothing late. Notes only.
- **457410**: Steam divides `CurrentValue` by a double where 1.0 multiplies by 0.2f, so Steam's source changed there
  and it can't be dual. **6513a0**: four forms of the GETIN case's fMod tests, no change.
- **612f90**: what VC10 if-converts is two constants 8 apart, into `sete; lea [eax*8 - 1]`. An empty inline call, an
  empty `__asm {}`, a nested block, a three-arm switch, a volatile read and a volatile parameter all leave it if-converted.
- **68dc60**: eleven more forms for the dead model-index store (uint16 inline parameters by value and reference, an
  inline switch, address-taken locals under `if (bDebug)`/`if (0)`, the line table's positive mad-driver test with
  bProbabilityOfChase): all leave nothing or are worse.
- Nothing new is dual; config/dual-patch.csv and the patched sha256 are unchanged.

**Learned**
- A local the DWARF doesn't have can change more than registers: it decides whether two compares are on one variable,
  which both compilers merge into one unsigned range test.
- VC10's out-of-line CMaths::Max in 557530 backs the if/return Min/Max that solo38 is putting in Maths.h.

**Next**
- 604500's empty-looking arm: find a statement that leaves two compares and a dead pointer store (1.0) behind.
- 614720: why both compilers refuse PlaceCouple where both originals inlined it, with its body matching.
