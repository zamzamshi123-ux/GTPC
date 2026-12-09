# Of equal-use walking-pointer candidates, the middle-numbered one survives

Family: loops

**Symptom:** a loop's walking pointer starts at the wrong element of a row, and every displacement in the loop is off by the
same amount (45f380's inlined ScaleAll: ours starts at `&xx[1]` and reads `[eax - 14h]..[eax - 0Ch]`, the original
starts at `&xx[2]` and reads `[eax - 18h]..[eax - 10h]`). The code is otherwise the same.

**Try:** the loop optimiser's pairing routine (C2 10742b27) pops the same-stride address candidates in descending number
and merges each pair into the one with more uses, the later one on a tie. With three candidates of 3 uses each, the
first pair goes to the second candidate, which then has 5 uses and beats the third, so the MIDDLE-numbered address
survives (ivhook: `3106/3104 3/3 > 3104`, `3104/3102 5/3 > 3104`). The numbers follow the order in which the addresses
are first worked out, so reordering the row's statements only moves the pointer by changing the code, and extra reads
of the same element (`a[k] = a[k] * s`, a dead store) add no uses. Reference locals defined ahead of the statements
renumber the addresses without moving a load or store: `float &First = row[0]; float &Third = row[2]; First *= s;
row[1] *= s; Third *= s;` made the third element the middle one and gave the original's pointer (45f380, FAKEMATCH
#2781). The two references also moved every late temporary down by 32 (one pool of early temporaries less), which two
more terms in the function's dead-block probe put back.
