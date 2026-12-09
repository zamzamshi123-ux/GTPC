# cl 13 ranks a memory operand by its symbol's rank shifted left 8, and a product by the higher plus twice the lower plus 48, and pointer locals only take early temporaries away

Family: floats

**Symptom:** a cl 13 commute puts a `[$T]` or `[tvN]` memory operand on the other side of a local, or a product's
terms in a sum the other way round, and the symbol ranks you know (a symbol `32n`, a square `96n + 48`, a late
temporary `64n`,
[11-25-1407](2026-11-25-1407-c2s-numbers-can-be-replayed-from-one-hooked-log-so-a-count-pads-window-can-be-predicted-before-compiling-a-form.md))
don't predict it. Or a numbering pad looks payable by c13's pointer-local lever
([11-27-0130](2026-11-27-0130-cl-13-early-temporaries-removed-in-the-import-walk-move-later-pools-so-a-pointer-local-for-a-repeated-plain-array-index-is-a-readable-numbering-lever.md)).

**Try:** use these two rules, measured in round 8 (2026-11-27, no PRs) with the pool-hooked logging C2:

- **A memory operand** (pal, zsrv's scratch `fm/pal/k2`: pv.py, st.py, dec.py) ranks `(rank(sym) << 8) mod 65536`
  (+8). So a c1 or `$T` symbol n ranks `8192 * (n mod 8)` and a late temporary `16384 * (n mod 4)`. `[$T] * local`
  puts the `$T` first iff `n mod 8 >= 3` against a local numbered about 548 to 551 (0x44c0), and a tv iff
  `n mod 4 >= 2`. Measured on #2781's case 5 `*= OldScale` (replay.cpp): `$T1316/1218/1219/1221/1194/1292` rank
  0x80, 0x40, 0x60, 0xa0, 0x40 and 0x80 (high byte), and tv3139, 2964 and 3134 0xc0, 0x00 and 0x80.
- **A product's rank in a sum** (rdt, `fm/rdt/k`, site.py checks the rank conditions from a hooked log) is the higher
  operand's rank plus twice the lower's plus 48, with a symbol at `32n mod 65536`. For a square that is
  `32n + 64n + 48`, the `96n + 48` already known. It predicted every logged decision in CRope::Update.

**Where the pointer-local lever stops** (pal, all eight cl 13 numbering tags re-measured, 95 try-funcs on #2739 alone):

- a pointer copy of a cast (`CPacketCamera *pCamera = (CPacketCamera *)pPacket;` per case) is code-neutral, +1 c1 and
  0 c0, and adds late temporaries only from its own statement on (+43 for case 5's, +197 for eight), never ahead of an
  earlier case's site;
- a reference or pointer local for an element written in the same statements (CRope's `aCoors[Point]`,
  `aSpeeds[Point]`) changes the code. One for elements only read (`aCoors[Point - 1]`, `aSpeeds[Point - 1]`) is
  code-neutral and reshuffles the c1 free-list reuse of later locals without changing any total;
- a constant-index repeat (`m_aWheelAngularVelocity[1]`, `aPathNodeList[0]`, `aCoors[0]`) folds into the base's
  displacement, so there is no early temporary to remove;
- so pointer locals only ever *remove* early temporaries, or add c1 and late ones. A site whose budget is to raise
  numbers or open more early pools can't be paid by them: #2721 (raise-only, the y/z split members have to wrap past
  65536), #2881 (one more early pool), #2740 site 1 (+721 or +722 late temporaries ahead of the address), #2781's
  probe (5 more early pools) and #2970's c0 route. #2104 needs a net +11 to +17 c1 and +1 c0, and its only array repeat
  is a constant index. #2739 and #2748 aren't counts but first-reference orders.

The closest new forms, none landed: #2781 with the typed packet pointers in all eight cases and the probe kept is 2
bytes off at +76f, and case 5's pointer alone fixes case 5's site but leaves the 12 GetSlot flag tests (27 bytes at
+3cb). Those need +123 to +170 late temporaries ahead of case 1's test (main's replay.cpp:2199) or the probe's five
early pools. For #2739, pal's probe-free `float DotPr = WeightSpeed.y * Diff.y + WeightSpeed.x * Diff.x +
WeightSpeed.z * Diff.z;` is 4 bytes off at +8dc (only `DotPr * Diff`'s z and y products load the other way round);
rdt's and rd2's sharper reading of that function is
[11-27-0447's CRope file](2026-11-27-0447-crope-updates-x-members-are-numbered-by-the-inliner-at-operator-minus-equals-and-operator-minus-and-a-c2sim-replay-shows-no-backed-form-pays-both-of-its-sites.md).
