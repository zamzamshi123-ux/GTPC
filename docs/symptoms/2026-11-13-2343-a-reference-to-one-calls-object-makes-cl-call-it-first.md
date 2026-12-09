# A reference to one call's object makes cl call it first

Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.

Family: order

**Symptom:** a comparison of two calls of the same member function on members of two pointers (`pPed1->m_Entity.Get()
== pPed2->m_Entity.Get()`) calls pPed2's first, whichever side of the `==` each call is on, where the original calls
pPed1's first: three registers trade places (`lea esi, [ebx + 294h]` against the original's `[edi + 294h]`, `cmp ax, bp`
against `cmp bp, ax`). Voice locals give the order but drop the second object's address out of its callee-saved
register (234 bytes). Seen in `CAEPedSpeechAudioEntity::RequestPedConversation` (4e50e0).

**Try:** a block-scope reference to the object that should be called first, declared just before the test
(`CAEPedSpeechAudioEntity &PedSpeech1 = pPed1->m_PedSpeechAudioEntity; if (PedSpeech1.GetAllocatedVoice() == ...)`):
4e50e0 matched (FAKEMATCH #2335, which local the original had is unknown). A pointer local to it declared after one to
the other object also matches; references to both with pPed1's first (4 bytes), pPed2's alone (4), both swapped in the
test (3) or one at the top of the function (35 masked instructions) don't.
