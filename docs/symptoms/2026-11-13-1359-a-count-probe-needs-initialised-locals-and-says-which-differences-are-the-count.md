# A count probe needs initialised locals, and it says which of a draft's differences are the count

Folded into docs/decompiling.md#count-fragile-functions on 2026-11-14.

Family: tools

**Symptom:** a near-miss draft has several operand-order differences that the commute log puts down to C2's symbol
numbers, and it isn't clear whether they are one missing count or several things. Declaring unused locals to move the
numbers does nothing.

**Try:** a bare declaration (`float fPad0;`) that nothing refers to gets no number from C2 (twelve of them ahead of
`CCam::Process_FollowCar_SA`'s first statement, 5245b0: the same bytes as none). An initialised one (`float fDummy0 =
0.0f;`) does, though its store is dropped. As a probe only, never to keep: in `CCam::Process_M16_1stPerson` (5105c0,
147 bytes, three places) one or two change nothing, and with four to seven the beta blend's operands come out as the
original's (`(1 - fRate) * StickBetaOffset` first) while the other two places stay as they were. So that blend is the
count (four more referenced locals or front-end temporaries ahead of it), and the alpha blend's spill of
StickAlphaOffset and the bump's first product are something else. From three dummies on the frame changes too
(another length), so the probe can't be the fix and the bytes it leaves aren't a measure: read the sequence diff.
