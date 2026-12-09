# Two dropped ranges' reload order follows their first-pass range ids

Family: locals

**Symptom:** a function matches under `/DNONMATCHING` (try-func `--flags`) but not in the build, or the other way
round, with two reloads after a block swapped (`mov esi, [curTime]; mov edi, [this]` against the original's `this`
first) and the frame list following it. The colour log shows both ranges dropped at the same prios in both builds;
only their first-pass ids differ (`dropped id=5 _curTime$` under /DNONMATCHING, `id=10` in the build, `_this$` 8 in
both), and the two split pieces take new ids in the reverse of that order, so the reloads swap.
`CCam::Process_DW_BirdyCam` (51b850): Camera.h's NONMATCHING-only members shift the file's symbol numbers.

**Try:** the low range ids follow the file's symbol numbering, so the order is count-fragile: in-body named locals
declared ahead of the variable move it. In 51b850 one to three unused `int32 nPadN = 0;` before curTime changed
nothing and four to eight matched (tagged FAKEMATCH #2756, as nothing backs them). Check the build, not only
`--flags /DNONMATCHING`, before accepting a function in a file with NONMATCHING header members.
