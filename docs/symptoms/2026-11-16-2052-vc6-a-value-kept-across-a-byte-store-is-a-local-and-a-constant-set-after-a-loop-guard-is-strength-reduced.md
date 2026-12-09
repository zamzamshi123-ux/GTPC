# VC6: a value kept across a byte store is a local; a constant set after a loop's guard is strength-reduced

Family: locals

**Symptom:** the SDK object holds an array element in a register across a store through a pointer (75f0b0:
`mov eax, [4*edi+D3D9NumConstantsEffect]; test eax, eax; ... sub cl, al; mov [esi+2], cl` in one arm and
`mov [esi+2], bl; add ebx, eax` in the other), where ours re-reads it in each arm, and as a BYTE load
(`mov cl, byte ptr [4*edi+...]`) under the `(RwUInt8)(a - arr[i])` cast. Making the array `static` doesn't change it.
Separately, a constant's first store sits AFTER a loop's guard (`jbe` then `mov [esp+18h], 6`), and the loop's tail adds
to it alongside the counter, where ours stores it ahead of the guard.

**Try:** read the element into a local first (`const RwUInt32 n = arr[effect]; if (n != 0) ...`): 75f0b0 went from
348 to 294 masked and its round-robin scratch turns came back into step from the start (one extra pick in the prologue
had shifted every later `RwEngineInstance` load by one register). For the constant, derive it from the loop counter
inside the body (`constant = 6 + base * 2;` with no `+= 8`): VC6 strength-reduces it and sets it up in the preheader
(356 -> 354, the directional-light loop exact). A call result pushed before the other arguments are set up
(`call [ecx+0ch]` then `lea edx, &shader; push edx; push eax`) is the same rule as rw7's pointer arguments: a separate
statement into a local (294 -> 290). All three are tagged FAKEMATCH (#2898), as their names are made up. A quick way
to see a rotor shift: list the register of every `mov reg, [RwEngineInstance]` in both objects and line the strings
up (`dacdac...` against `cdacda...`).
