# 2026-11-15: colgap, five colouring gaps worked out with the exact model

**Done.** For 4dfe30, 6cf1a0, 71a220, 4e6550 and 6e1a60 I logged each file with #2451's extra hooks (helpers/idareg
hk.py's delete/visit2/block, WITHOUT its `scan` hook, which now collides with patch-c2's own `dropped` hook at 10722f3d;
patched only this worktree's logging C2.DLL and restored after), read each range's per-block contribution with
helpers/idareg/pb.py, and recorded the exact requirement in each draft's comment. No draft changed code; none matches.

- 4dfe30 readAudioStreams: with NumSectors computed before the NumBytes store (symptom of the same time) the tail is the
  original's shape and the gap is exact: pSound one more def/use in the join block (w 2, n 14: +56, a tie won on
  order). A probe confirmed the registers. No reference without code exists there; that form is 65 masked against 19.
- 71a220 ProcessCurrentString: FirstWord needs 22, not 23 (it wins a tie on order). FirstWord is dead through the
  newline arm; the candidate blocks are listed in the comment. Declaring it initialised gives +6.
- 4e6550 AddSayEvent: the original also keeps constant 2 in ebx (`mov ebx, 2; cmp [esi+92h], bx`), so the colour log
  isn't the gap; only where ebx/ebp are saved differs.
- 6cf1a0 SetupSuspensionLines: tv684 can only have ebx/ebp, both taken by higher ranges; the split's register piece
  and memory part are the original's, only the store's place (def vs piece end) differs.
- 6e1a60 DoVehicleLights: dotProd's integer ranges are unlinked with no ebx holder shown in the log; +19 would only get
  it ebp.

**Learned.** Two of the five "colouring gaps" aren't priority questions (4e6550's saves, 6cf1a0's spill store), and a
third (6e1a60) loses ebx for a reason the colour lines don't show. The tie rule (higher order first) takes one point
off 71a220's requirement.

**Next.** 4dfe30: a codeless pSound reference in the case-2 tail. 6cf1a0: read how 1074d99c places a split range's store.
