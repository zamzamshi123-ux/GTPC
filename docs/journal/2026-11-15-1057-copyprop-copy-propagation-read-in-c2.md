# copyprop: when cl 13 copy-propagates a local, read in C2.DLL

From main at 2c326a45f. IDA copy: `~/.cache/gtasa-pc/ida/copyprop/C2.DLL.i64` (a copy of scratch13's), notes in its
`NOTES.md`. The decompile bridge was unreachable, so decompiling went through execute_python on that copy. Symptom:
2026-11-15-1057-cl-13-copy-propagates-a-local-unless-a-call-or-pointer-store-in-between-can-change-it-or-its-source.

**Finding the pass**
- With `/Og-` every copy is kept as an integer move, so the propagation is in the global optimiser.
- I patched each sub-pass of `globopt_main` (1073c99f) out in turn on a tiny case (a parameter's member copied through
  an inline getter, used in a loop with calls). Only `globopt_prune_kill_sets_to_escaped` (1073957e) changed the code:
  with it gone, every copy is kept (`mov eax, [p1+4]; mov [sb], eax`), the original's 6e91d0 shape.
- 1073957e walks the kill sets that `globopt_build_block_sets` (1073b4ca) builds for calls and pointer stores (list
  108707a8, members at +34h). It drops every symbol without the +5 value-4 mark. That mark is set only by
  `globopt_mark_escaped_address` (10735f68, at 10735fb1), for an address that reaches a store to memory or a call
  argument (via 1073a480). The prescan's value-2 "address taken" mark (1073d3b8) is a different one, and doesn't put
  anything in a kill set. Nopping 10735fb1 makes escaped locals propagate again (t5_deadesc, t6 c9).

**Tiny cases** (kit/t1-t7 in the IDA dir)
- Kept: a global source with a call between (b1, b6, b7 array element, b8 whole struct, b4 int), a pointer parameter's
  element (c6), an escaped local's array or scalar as the source (c7, c9), an escaped parameter (b10), a source struct
  whose member's address is passed anywhere (b3: the whole struct counts, its z member too), a destination local whose
  address is passed, even only inside `if (0)` (t5 deadesc), volatile.
- Propagated: a by-value parameter's member, whether read directly, through a getter (by value, const, or returning
  `const float &`) or through an inline taking `const float &`. Also a struct or array local filled from one, an
  unused `const float *q = &t`, a parameter with no address taken, an int, a whole struct, six uses, a use in an if
  arm after a call (c3), a function with an EH object (c4), and a dead store to the source inside the loop
  (t4 storeloop).

**Applied**
- 6e91d0 (#287): the original keeps the four Start*Waves copies and propagates P1.m_Z and P4.m_Z. So P1 and P4 aren't
  escaped (b3: that would keep the Z copies too), and the four locals themselves are in the kill sets. An `if (0)`
  passing their addresses gives the original's frame and its integer copies, with 61 bytes left (1361 before;
  `volatile` leaves 97). What's left is one scheduling window in the P4 block. Android's text and the DWARF don't show
  such code: 58 lines without rows in libGTASA between the switch's second Floor and CamPos, where Android has 11, is
  all there is. So the draft isn't changed; a note says what's needed.
- 4e2ee0 (#124): there is no call between `fRatio = fForwardSpeed` and the bike clamp, so kill sets don't come into it:
  with 1073957e patched out the clamp still compares against st(1). Escaping either variable doesn't change the
  compares either (857 and 746 bytes, as the frame grows). The original's text must have a second definition of fRatio
  that reaches the clamp, or a live redefinition of fForwardSpeed before it. Earlier agents' arm-by-arm stores were
  hoisted back into one. Note added; code unchanged.
- The other drafts whose comments say propagated or forwarded (TaskPartner 1357, TaskGangs 3460, PlayerPed 694,
  Camera 1526, streaming 2625, AEFrontendAudioEntity 152) are about forwarding a temporary or a call's result into an
  expression, or a constant. That isn't a memory local's copy, so this rule says nothing new about them. d3d9convrt.c
  is VC6's.

**Next:** the clamp in 4e2ee0, with two definitions of fRatio reaching it in a shape libGTASA's rows allow.
