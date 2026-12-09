# A `return false` behind `||` goes to the front of the epilogue's list: two ifs keep the first case's copy of a shared tail

Folded into docs/decompiling.md#the-block-layout on 2026-11-14.

Family: flow

**Symptom:** a big switch whose cases end in the same statements (`TakeControl(...); if (CameraObscuredByWaterLevel())
return false; return true;`) has every instruction of the original, but cl keeps a middle case's copy of each shared
tail where the original keeps the first case's, so the function is a few bytes longer and thousands of bytes off by
the count. `CCamera::TryToStartNewCamMode` (51e560): nine hunks by a sequence diff, 0x1c3c bytes against 0x1c30, the
fixed cameras' tail kept in MOVIECAM16's case where the original keeps MOVIECAM1's, and the `TakeControl`/water tail in
MOVIECAM16's too where the original keeps MOVIECAM20's (the first of the DW cameras).

**Try:** read the block log for which jumps are sunk and then handed back to the epilogue's label. A `return false`
that is `xor al, al; jmp` straight after an `||` test (`if (a > MAX || a < MIN) return false;`) is first merged into
the function's last `return false` (`merge sunk n=2 lines 7893-7886 at@7886 -> L122991@8118`) and, once that label
turns out to be the epilogue's, given the epilogue's label again (`retarget same jmp@7886 L122991@8118 ->
L98053@8121`). A jump C2 gives a label goes to the front of that label's list, and these are handed back from the
last to the first, so the first such case in the source (MOVIECAM16) ends up first in the list, and `merge tail`
keeps the first of each pair: everything merges into that case. The DW cameras' `if (...) { ...; return true; } return
false;` get the same treatment, which is what puts MOVIECAM20 first in the original. So the cases that must not be
first need a form whose `return false` isn't sunk that way: with the test as two statements, `if (a > MAX) return
false; if (a < MIN) return false;`, in MOVIECAM16, 18 and 19, only the DW cameras' jumps go to the front, MOVIECAM20
is first, the fixed cameras then merge into its tail one by one, and the original's layout comes out (the fixed
cameras' own tail in MOVIECAM1's copy). The code of each case is the same either way. `(a && b) || c` tests
(MOVIECAM1, 15, 17) aren't sunk and needed nothing. All three cases had to change: one alone is worse (5089 bytes).
FAKEMATCH #2246, as only the merge says which form it was. Why the fixed cameras end up in MOVIECAM1's copy and not
another's wasn't read off the log line by line: it's what the build gives.
