# 2026-11-17: dec10, Pad.h's three libGTASA inlines land with room made in Camera.cpp and sprite2d.h

**Done.**
- Pad.h has libGTASA's `CPad::GetFunctionKeyJustDown(int)` (in-class, PC's keyboard body, after `GetReturnJustDown` as
  the DWARF's order has it: Pad.h:265-269) and `DisableControlsCamera()`/`EnableControlsCamera()` (in-class, before
  `DisableControlsGarages`: the DWARF's inlined copy of EnableControlsCamera is Pad.h:807, among the in-class one-liners
  at 805-823). `CPad::EditCodesForControls` (541490) calls `GetPad(0)->GetFunctionKeyJustDown(C)` as Android does, and
  Camera.cpp's file-local `EnableControlsCamera(CPad *)`/`DisableControlsCamera(CPad *)` are gone, CamControl calling the
  members. Cost: +10 symbols in every unit that reads Pad.h.
- Camera.cpp: its fifteen mid-file includes are at the end of the top list, and Android's `train.h` is added; the
  HELI_CAM_* constants are in the top block at the DWARF's place, so FAKEMATCH #2103's Camera.cpp item is gone.
- sprite2d.h has CSprite2d's four members libGTASA's DWARF declares and ours lacked (`SetMask`, `DrawTriangle`, both
  `DrawRotated` overloads), declarations only, in the DWARF's order.

**Learned** (symptom 2026-11-17-1009).
- The windows at Pad.h's own line (pads after `class CPad`, not `/FI`): the four Pad.h units share 0, 2 and 63 only;
  518500 matches at 0, 2, 11 and 63. 517ea0 never failed. PedGroup.cpp doesn't read Pad.h.
- 518500 at +10: TheText is the last constant temporary let go (bucket 63, behind -129). 51a740: gHCM must go before
  the constant 20.
- With train.h and the includes at the top, Camera.cpp matches at almost every TheText shift; 52fe10 and 5bd830 follow
  every header in their units, and sprite2d.h is read by only those two and Camera.cpp among the fragile units.

**Decided.** The in-class forms, as the DWARF's line numbers have them, rather than bodyless declarations with bodies
elsewhere (which cost less but would be FAKEMATCHes). No pads: every symbol added is a declaration libGTASA has or
Android's include list. Of Android's Camera.cpp includes ours lacked, train.h went in; Boat.h and Stats.h didn't, as each
puts gHCM out of 51a740's window (the rest add nothing). Bodyless Pad.h forms were ruled out by the DWARF's lines, and
declaring every other CPad member libGTASA has and ours lacks with no mobile body (50, +50) lands at 60, where 518500 and
55a780 fail.

**Next.** The windows are narrow again: gHCM is at 15 (7-19), gHandShaker 30 (21-63), and 52fe10/5bd830 at 32. Frontend.cpp's
`CMousePointerStateHelper` constructor (FAKEMATCH #2103, Pad.h) is the next Pad.h item to try in-class.
