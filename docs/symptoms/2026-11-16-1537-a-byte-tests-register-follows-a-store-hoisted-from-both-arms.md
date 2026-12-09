# A byte test's register follows a store hoisted from both arms

Family: locals

**Symptom:** a flag tested as `mov al, [esi+44h]; test al, al` where the original has `mov cl, ...; test cl, cl`, just
after a pointer was compared and stored (`cmp eax, ecx; mov [esi+958h], eax; jne`). It looks like a round-robin turn,
but scratch13's rothook logs NO pick anywhere in the block: the byte test's register is made later and takes the first
free one, so eax was still live at the test in the original. CamControl 527fa0, the two-player block.

**Try:** write the store in the arms the test leads to (`if (flag) { p = v; mode = A; } else { p = v; mode = B; }`):
cl hoists the copies ahead of the compare as before, but eax stays busy at the test and it takes cl (8 -> 6). Android's
single store after the if/else gave 22, one store per outer arm 8. Invented unless the evidence backs it.
