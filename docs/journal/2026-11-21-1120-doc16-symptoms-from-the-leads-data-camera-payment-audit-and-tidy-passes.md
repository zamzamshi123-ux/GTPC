# 2026-11-21: symptoms from the leads, data, camera, payment, audit and tidy passes (doc16)

**Done:** went through the rules found since doc15 (#3683): lds7 #3686, datH #3687, cam #3691, pay9 #3693, datI
#3694, aud15 #3695 and tid1 #3696. crR (#3685), crT (#3689), crS (#3690) and crU (#3697, merged while this was written) wrote their own files
(`2026-11-21-0720-*`, `0826-*`, `0831-*`, `1049-*`), so they aren't repeated here. Each claim was checked against
main at dcbe32250 (source lines, data rows, the agents' splice and probe outputs).

New files:

- flow: [r15c keeps a one-`if` range test only in the original's order, two ifs fit either order](../symptoms/2026-11-21-1111-r15c-keeps-a-one-if-range-test-only-in-the-originals-operand-order-but-two-ifs-fit-either-order-so-the-rows-must-pick-one-if.md) (lds7);
- tools: [splice each respelled site alone to find the one that moves a location list](../symptoms/2026-11-21-1111-splice-each-respelled-site-alone-to-find-the-one-that-moves-a-location-list-and-a-bracket-can-fit-the-same-columns-as-another-pointer.md) (lds7);
- data: [a class template's static const in its header is a COMDAT per using unit, the first in link order kept](../symptoms/2026-11-21-1111-a-class-templates-static-const-defined-in-its-header-is-a-comdat-per-using-unit-and-the-exe-keeps-the-first-in-link-order.md) (datI);
- locals: [an include added to the header a unit reads first pulls whole headers ahead of its key](../symptoms/2026-11-21-1111-an-include-added-to-the-header-a-unit-reads-first-pulls-whole-later-headers-ahead-of-its-key-so-androids-includes-can-pay-in-either-direction.md) (pay9).

Extended rather than duplicated:

- 11-21-0714 (function statics): datH's 8-aligned 64-byte `.bss` arrays (envMatrixBuilding stays by analogy only) and
  TimeCycle's `TUNNEL_EXTRA_COLOUR`;
- 11-21-0836 (literals): Init_overlay's 3.35f/5.85f in its startup initialisers (datH);
- 11-21-0826 (crT's colours): mblur's BlurOn and drunkColor landed, the bool padded to 4 (datI);
- 11-20-0044 (what a pad costs): a used local whose values cl folds still pays C2 numbers, LookBehind's
  DistanceInFront (cam);
- 11-21-0444 (cwpredict): its UNKNOWN for 51a740 measured DIFFERS (cam), templates not modelled (datI);
- 11-19-2311 (payments): copy the DWARF return type too, GetZBufferRasterInfo (aud15);
- 11-20-1052 (re-measure): name the PR a window in a comment was measured after (aud15);
- 11-21-0720 (Camera's own stream): corrected with crU's PCH key for 51b850 (`CVector::CVector`, 8075, read from
  crU's Camera.cpp constant log), and Camera's room after #3693 (-9..+1);
- 11-20-1317 (Camera's cost): a correction note that TheText/TheCamera aren't in the PCH (crR had said so only in its
  own file).

tid1's stale-range rule was already added to doc15's brace-balance file by tid1 itself, so nothing new there.

**Learned:** two of these turn on reading the rows together with the bytes: the bytes ruled out only the one-`if` forms of
RsSetPresetView's test with `viewNum < 0` first, and the rows picked the one `if` over the two-if forms. A folded local and a header template static both
cost something different from what a quick count says (C2 numbers for the first, 0 symbols for the second), so both
were measured rather than predicted.

**Next:** Leads left by these passes: mblur.cpp's unnamed `0, 1, 2, 0, 2, 3` and `1` (8d5d50, 8d5d64), specialfx.h's
m_colDiamond (maintainer, PCH), #3622 (nothing backed fits 51a740's window).
