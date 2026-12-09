# Pay a count window by giving back an earlier PR's payment declarations first, price with il-dump, and measure the room the trade spends

Family: tools

**Symptom:** a backed move (a body out of its class, a definition at its DWARF place) breaks a count-fragile function
by a few symbol numbers, and no declaration PC has is left to pay with. Round 11's case was PedGroup.cpp's window
(5f7800 and 5f8180, joint room -3..+2), which blocked three backed changes at once: CStore's ForAllItemsUsed after its
class, the six GetEventPriority bodies #4244 kept in class, and PedAttractor's operator new/delete in the `.cpp` (cp5,
#4248's notes).

**Try:** the removal rule of
[11-26-1812](2026-11-26-1812-a-count-payment-adds-only-what-pc-has-and-may-remove-a-dwarf-declared-member-pc-lacks-though-the-original-probably-had-it-as-an-unused-inline.md)
stands; what round 11 added is where to look first and how to price.

- **Look first at what an earlier PR added only as a payment.** aud105 (#3750 7216609346) found pay4:
  `static int CountEvents();` and `static int CountTasks(SArray<CTask *> &);` in both CInformFriendsEventQueue and
  CInformGroupEventQueue. libGTASA's DWARF declares them (libGTASA's Events.h:153-154, :206-207) and no libGTASA unit
  defines them; PC has no row, label, symbol, code or data for them; and #3528 (pay2, d6474b4ae) had added them with
  "they pay for the count-fragile units' header moves (#3499)". pgp (#4251) gave back both queues' `ms_iQueueSize`
  (libGTASA's :158, :211) the same way. aud107 (#3750 7218946072) re-checked all six against the exe: the queues'
  ten `.text` references are all Add, Flush, Process, the arrays' two static constructors (84ba30, 84ba60) and two
  atexit destructors (8561f0, 856210); Events.obj's `.bss` (0xf8 bytes at a9afa0) is six header-constant dwords and
  the two arrays with no free dword, so `ms_iQueueSize` has no slot. Main's Events.h:86-92 says so.
- **Price with il-dump, not symcount.** symcount (crY2's counter) prices ForAllItemsUsed after the class at +2 (17 →
  19), and cp5's trial broke 5f8180, so the real cost was at least +3. pgp's il-dump of PedGroup.cpp (key: the
  CTaskComplexSequence ctor/dtor and CTaskSimpleChat's vftable; `fm/pgp/kit/price.py`) measured:

  | item | symbols in PedGroup.cpp |
  |-|-|
  | (a) Store.h's ForAllItemsUsed after the class | +3 |
  | (b) Events.h's last six GetEventPriority bodies after the classes | +6 |
  | (c) PedAttractor's operator new/delete in PedAttractor.cpp | -91 (-27 mod 64) |
  | CountEvents x2 (-1 each), CountTasks x2 (-2 each) | -6 |
  | `ms_iQueueSize` x2 (a static data member, -2 each) | -4 |
  | SetFacialResponseTaskType | -2 |

  a + b + pay4 + `ms_iQueueSize` = -1 in PedGroup.cpp, which landed (#4251). Adding SetFacialResponseTaskType too (-3)
  breaks train.cpp (room -1..+32), whose tail shift equals PedGroup's.
- **An in-class body can carry a whole instantiation.** (c)'s -91 is the `CPool<CPedAttractor>` instantiation plus
  GetPedAttractorPool, which PedAttractor.h's in-class new/delete cause in every reader: seven fragile units
  (AEPedSpeech, carai, carctrl, Init_overlay, EventHandler, PedGroup, train). It needs +24..+29 or -35..-40 in all
  seven, and neither Android's PedAttractor.h nor the DWARF has anything to pay with (its only extras, CPedGroups' Save
  and Load at libGTASA's PedGroup.h:510/511, have no PC row). So (c) is blocked. Read as evidence, the original's
  readers had about 27 (mod 64) more symbols there than ours would without the instantiation.
- **Measure the room the trade spends.** Store.h is in the precompiled header, so (a)'s +3 reaches every `/Yu` unit,
  and only PedGroup's stream was paid. aud107 measured the trade with cwprobe `--full` (26 of 26 at shift 0 on both
  sides), main d9ebb717a → #4251:

  | stream | rooms |
  |-|-|
  | `/Yu` units (+3, unpaid) | Camera -7..+5 → -10..+2 (51a740 binds), Stats -4..+4 → -7..+1, ControllerConfig -6..+6 → -9..+3, TaskAttack -31..+5 → -31..+2, TaskPolice -6..+32 → -9..+32, shopping -10..+32 → -13..+32, AEPedSpeech -2..+32 → -5..+32 |
  | Events.h readers (-1) | PedGroup -3..+2 → -2..+3, EventHandler -7 → -6, Init_overlay -14 → -13, train -1..+32 → -0..+32, carctrl -19..+5 → -18..+5, gangwars -31..+30 → -30..+31 |

  Upward room is the scarcer kind: nearly every backed #3750 change adds symbols (a body out of its class costs 1
  plus 1 per parameter, [11-27-1530](2026-11-27-1530-cl-13-writes-a-class-templates-copies-in-rounds-each-rounds-in-class-bodies-ahead-of-its-after-class-bodies-so-where-a-body-is-decides-its-place.md)),
  and #4254's Flush (+1 everywhere) landed right after. So before the next change in the precompiled stream, measure
  Stats, Camera and TaskAttack first. No backed -3 for the `/Yu` stream was found: any -3 there also hits PedGroup
  (down room -2) and train (-0), and ColPoint.h's SetLightingA/GetLightingA, the only #3528 candidate tried, sit among
  one-line in-class inlines, which is #3296's open line-spacing question (sum6 6).

aud107's caveat, for the record: the DWARF proves the original's Events.h declared all six, so a give-back moves our
header away from the original's text. It's allowed as a count payment under the 2026-11-23 rule and its precedents
(#3949, #3905, #4122, #4125, #4202, #4232); "give-back" describes #3528's motive, not the original. If the maintainer
ever rules that DWARF-proven declarations stay, these six come back at -10 in PedGroup.cpp. #4251's comment names the
DWARF lines.
