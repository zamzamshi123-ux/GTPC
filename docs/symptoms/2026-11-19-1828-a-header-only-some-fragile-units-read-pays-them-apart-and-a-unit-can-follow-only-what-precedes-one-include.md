# A header only some count-fragile units read pays them apart, and a unit can follow only what precedes one include

Family: locals

**Symptom:** moving #3042, #3043 and #3052's bodies into their headers (2026-11-19, inl) moved PedGroup.cpp's 5f8180,
Camera.cpp's 51a740 and 518500, ControllerConfig.cpp's 52fe10, carctrl.cpp's 430050, Stats.cpp's 55a780 and
AEPoliceScannerAudioEntity.cpp's FinishedPlayingScannerDialogue (4e6c30) in turn, as each payment tried fixed some and
moved others. Vector2D.h reaches all of them, so a Vector2D.h addition can't separate Stats from PedGroup. Rect.h is read
by PedGroup, Camera, ControllerConfig, carctrl and Init_overlay but not by Stats, EventHandler, shopping, train or the
audio units: the Vector2D.h set sized for Stats (19) plus Rect.h's members sized for the rest (15: `GetCenter`,
`operator==` and `operator!=`, 5 each) put every unit in its window at once. And 4e6c30 moves with Vector.h (CVector's
`operator*(CVector, CVector)` there swaps its two loads, as Physical.cpp's old comment said) but not with Vector2D.h or
Rect.h: top-of-file pads move it (it keeps its bytes at -3 to +5 or +34 to +45 from main), pads just ahead of its file's
`AE_PS_*` globals don't, and `il-dump.py` puts every class from CMatrix on after `AudioEngine` in that unit. So the
symbols it follows are all ahead of AudioEngine.h, and nothing included after it reaches it.

**Try:** before choosing a payment, list which fragile units read each candidate header (a transitive walk of the
`#include`s is enough) and where in each unit it comes against the unit's key symbol (`il-dump.py --grep ''` sorted by
number shows the order classes arrive in). A header read by only some of the units pays them separately; a header that
comes in after the key symbol costs that unit nothing.

The narrowest case is a header that, of all the fragile units, only one reads ahead of its key. A payment there moves
that unit and nothing else. pay14 (#3833) listed each fragile unit's headers from cwbase's `x.i` `#line` lists
(`~/.cache/gtasa-pc/enum/pay14/hdr-*.txt`). For Init_overlay they include Coronas.h, CustomCarPlateMgr.h, onsctime.h,
2dEffect.h and credits.h. It paid Init_overlay's -6 in Coronas.h, CustomCarPlateMgr.h and glass.h with DWARF-only
member declarations
([11-19-2311](2026-11-19-2311-a-count-payment-is-a-declaration-libgtasas-dwarf-has-and-no-libgtasa-unit-defines.md)),
and cwpredict gave "no key moves" for 5bd830 and ALL KEEP elsewhere.
