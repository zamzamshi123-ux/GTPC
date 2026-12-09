# An element pointer gets its home slot back once the other reads go through it as well

Family: locals

**Symptom:** a loop takes `CFoo *pInfo = &gaArray[i];` and the original works out `i * 9` once, scaling it by 4 in both
addresses: `lea ebx, [eax+eax*8]; mov cl, [ebx*4 + gaArray+10h]; lea ebx, [ebx*4 + gaArray]; mov [esp+30h], ebx`.
Reading the test through the array (`gaArray[i].m_bActive`) shares i * 36 instead (`lea; shl 2`), and puts the loop
counter in another register. Reading it through the pointer (`pInfo->m_bActive`) gives the original's top, but pInfo
then keeps ebx for the whole loop and gets no home slot: the frame is 4 bytes smaller and every later register choice
moves (CProjectileInfo::Update, 738b20: 18 masked lines off, then 196).

**Try:** look for the loop's other reads by index (`gaArray[i].RemoveFXSystem(false)`) and send them through the pointer
too. In 738b20 that alone took it from 196 to 7 lines: pInfo got its slot store before the `je` and its reloads in the
heat seeker's part. Each read by index is another use of the i * 36 address, and these extra uses change how pInfo's
range is coloured. Unless the rows back the pointer spelling, it's an invented form (FAKEMATCH #2820). The last 7 lines
(moveVec's Magnitude summing z, y, x where the original sums x, z, y, and two alignment pads) were a count of valued
locals: declaring vecTestPos and fx, fy, fz without their DWARF values gave the exact bytes.
