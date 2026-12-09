# 2026-11-13: ComputeRouteRoundEntityBoundingBox matches (ch9)

**Done.** `CPedGeometryAnalyser::ComputeRouteRoundEntityBoundingBox` (5f3dd0, 7264 bytes, #238) matches. The draft
was Android's text and 43 bytes short. A structural read of the original's integer code found seven statements that
differ from Android's (the int sides tested in the tolerance loop, the `||` operands of the plane test, two `&&` arms
for a path clear on one side, `== 1 ? 1 : 2` for the forced direction and the return, `else if (iChosenPath == 2)`,
and the length loops, where the draft had left Android's form), which took an aligned diff from 809 lines to 185 and
gave the original's frame. The rest was x87 operand order.

**Learned.** Two counts decided the operand orders, and they're independent: the valued locals (3 or 4 more than
Android's text), and the numbers of C2's own temporaries, one higher modulo 4, which only the two bounding-plane loops'
dot products follow. Both are in docs/symptoms/2026-11-13-0627-*.

**Decided.** Three named locals reach both counts (`iStartSide`, `iTargetSide`, and `fDir` in the first path's loop),
tagged FAKEMATCH #2151: nothing in the binary says which locals the original had, and `fDir` in only one of two twin
loops isn't how anyone writes it.

**Next.** #2151: a natural source for the counts. train.cpp's and InteriorGroup.cpp's drafts.
