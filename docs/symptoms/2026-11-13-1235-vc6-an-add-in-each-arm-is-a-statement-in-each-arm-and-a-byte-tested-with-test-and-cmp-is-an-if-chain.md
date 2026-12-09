# VC6: an add in each arm is a statement in each arm, and a byte tested with `test al, al` and `cmp al, 1` is an if chain

Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.

Family: flow

**Symptom:** a RenderWare draft under VC6 is 4 bytes of frame over the original and has one arm of an `if`/`else if` in
line where the original has it out of line, after a `ret`, jumping back. With registers masked two things stand out:
the original adds a size to a running position inside each arm, right after that arm's read
(`mov ecx, [esp+14h]; add ecx, edi; mov [esp+14h], ecx`, twice), where the draft adds once after both arms from a slot
it kept the size in; and the original tests a byte with `test al, al; je ...; cmp al, 1`, where the draft has
`and eax, 0FFh; sub eax, 0; je ...; dec eax`. `RtBMPImageRead` (7cdf60): 292 instructions of 571 off.

**Try:** write what each arm does in each arm (`position += size;` after the read's test in both, none after the
`else`): VC6 doesn't merge the two adds, as the arms differ ahead of them, and the size no longer lives across the
arms, which was the extra slot. That took 7cdf60 to 50 instructions. The byte is an `if (b == 0) ... else if (b == 1)
... else` chain: a `switch` on a byte widens it and subtracts. With the chain the function matched, and the last free
and close moved up behind the run length arm by themselves, as the chain's arms end differently from the switch's.
Android's rtbmp.cpp has one `position += size` after the arms and a `switch`.
