# A division by a constant is the same multiply, but not always the same numbering

Family: floats

**Symptom:** a matched function writes `x * 0.2f`, `x * 0.0125f` or `x * 0.01f` where Android's text (and libGTASA's
`vdiv` rows) divides by 5, 80 or 100, and switching to the division changes bytes in a count-fragile function although
each site alone compiles the same.

**Try:** switch site by site and keep what stays exact. cl 13 at /O2 compiles `x / k` for any float constant k as
`fmul [__real@<1/k>]`, the same constant and instruction as the reciprocal literal (measured for 2, 3, 5, 10, 20, 80,
100, 255 and 1000, and for a double and an int dividend), and in nine functions the division matched as it was. But in
`CCam::Process_M16_1stPerson` (5105c0) Android's `(FOV / 80.0f)` matches in the mouse arm's pair alone and in the pad
arm's pair alone, and in all four turns the bump's product round (13 bytes): the division still costs something in
the numbering before it becomes the multiply. And an unbracketed `FOV / 80.0f * (5.0f / 70.0f)` folds the two constants
into one (`fmul` by 1/1120, 1155 bytes in `Process_FollowPedWithMouse`), as a variable-first chain does
(2026-11-14-1921), so where the original keeps `fmul 0.0125; fmul 5/70` the quotient needs its own brackets.

So a multiply by a reciprocal in PC's bytes doesn't tell `x / k` from `x * (1.0f / k)` or a named reciprocal local:
rvn (#3713) found that CalcColoursForPoint's `/ 255.0f` (TimeCycle.cpp:794-799) and Android's
`const float inv255 = 1.0f / 255.0f;` with six `*= inv255` give the same bytes, so a sweep's "PC excludes Android's
form" there was wrong. Only the rows can choose between them
([11-21-1700](2026-11-21-1700-identical-bytes-under-both-compilers-dont-back-a-text-and-a-compound-times-equals-has-one-column-where-x-equals-e-times-k-has-two.md)).
