# 2026-11-16: g45: PlayBackThisFrameInterpolation matches

**Done.** `CReplay::PlayBackThisFrameInterpolation` (45f380) MATCHES (8 masked -> 0), accepted with FAKEMATCH #2781
covering its four invented parts: the loop test's self-comparison (t45f), the packet byte read three times, the case 5
dead-block probe (f45, now 35 terms) and the forced ScaleAll helper with two reference locals.

**ScaleAll's walking pointer.** ivhook (ida/latch/kit) shows C2 10742b27 popping the three same-stride candidates in
descending number; on the 3/3 tie the later one survives, so the middle-numbered address always wins. Statement order
moved the pointer only by moving the code (`0, 2, 1` gave `&xx[i + 2]` but 11 masked); extra reads and dead stores
added no uses. `float &First = row[0]; float &Third = row[2];` ahead of the products renumbers the addresses alone
(docs/symptoms/2026-11-16-0455-of-equal-use-*). The references cost one pool of early temporaries (every late
temporary -32), which two more probe terms put back (8 -> 5 masked).

**Head and case 1.** One fault: the buffer pointer's load was coalesced with pPacket, so it took no scratch turn and
case 1's index took eax. The commute order wasn't it (a +3 shift put field_0 first with no change). Reading the packet
byte through the full expression in the test, for pPacket and in the switch gave the `lea` and case 1's ecx (5 -> 0;
docs/symptoms/2026-11-16-0455-a-value-read-again-*).

Checks: build.py matches, try-func --all 0 failed, --nonmatching links, check-relocation shows only the 15 known bytes.
Helpers: .wt/g45/build/rt/ (ivp.py: logging compile with ivhook installed, prints the pairing, the pointer's start,
the probe orders and the rank; v1-v7.py the sweeps).
