# A difference subtracted in each arm of a select is stored before the call

Family: floats

**Symptom:** the original computes a call argument like `(c ? a.y : b.y) - v.y`, stores it right after its `fsub`
(`fstp [esp+1Ch]`) before the next argument's select, and pushes it later from memory through an integer register
(`mov ecx, [esp+1Ch]; push ecx`; or `fstp [esp+N]; mov edx, [esp+N]; push edx`). Ours keeps both differences on the
x87 stack and stores them into the argument slots (`sub esp, 0Ch; fstp [esp+8]`), with a frame 4 bytes smaller. A named
`float fY = ...;` ahead of the call stores only the first: the second, defined in the call's own block, is forwarded
into its argument.

**Try:** the subtraction inside each arm, `c ? a.y - v.y : b.y - v.y`. The difference then has two definitions, so cl
doesn't forward it into the push, and it goes through a slot as a named float used only as an argument does; the arms'
identical `fsub` is merged after the join, so the code is the same but for where the value lives. In
`CTaskComplexProstituteSolicit::ControlSubTask` (6669d0) both offsets of `ApplyTurnForce` written this way gave the
original's frame (0x30) and every store and push, 18 masked instructions to 0 with the quit path's own fix (FAKEMATCH
#2754: libGTASA selects one vector pointer for both, so its rows can't show where the original subtracted).
