# 2026-11-14: solo27, the EH alias over the drafts with exception handling

**Done**
- Ran the `frame alias` line (#2409) over every game draft with an `eh_unwind` funclet. There are 21. solo23 had
  covered 15. Of the other six, I took the two that are free now: `CAEFrontendAudioEntity::AddAudioEvent` (4dd4a0,
  alias `{newSound}`) and `CRunningScript::ProcessCommands1900To1999` (46b460, alias of the cases' escaping locals).
  Both have the original's frame size (0xd4, 0x13c), so the alias doesn't explain what's left in them. Their comments
  put that down to the zero's register and the tail merges. Automobile's two, Camera's and carai's were left out, as
  the task said.
- StencilShadows' `sub_70fae0` and `someShittyCrash_afterCarBlownUp` (#300, claimed): the alias on every call that
  has one is `{vecTip, vecOrigin, invMatrix}`. All three are function-scope escaping locals, which every group has, so
  no later block can free them. A scratch hook that also printed each call's line showed which calls have it. That
  led to the new symptom: calls in an EH state get the state object's scope group, and the last group goes only on
  calls outside any state, including the destructors at a scope's end.
- The frame model, with conflicts taken off by hand: freeing vecOrigin and vecTip from the else arm's vecFar* alone
  gives the original's slots for both (vecOrigin with vecFarA, vecTip with a vecFar). The frame is still 12 bytes
  short, as in the block form, so the original has one more 12-byte slot elsewhere. Freeing only vecOrigin from vecFarA
  gives the original's size (328) but leaves vecTip alone, which the offsets say it isn't. I found no source form that
  frees them from the vecFar* and from nothing else. Their escape keeps them live to the end of their scope, and
  `~CMatrix`'s alias keeps them live to the end of the function, and both cover the else arm. Small tests of a
  temporary for the sum, an inlined helper for the else arm, and the block forms all gave the same conflicts. The
  drafts' comments say this. No code changed.

**Decided**
- No variant kept. The block form (`{ CVector vecOrigin ...; vecLocalLight = vecTip - vecOrigin; }`) is 1253 bytes off
  against 1705, but it's 12 bytes too small and has no sign in the original's code, as zsrv's note already says.
- The per-call line stays a scratch hook. #2409 is open, so a `calls` list of lines could go in a later tools PR.

**Next**
- StencilShadows: the extra 12-byte slot. The original computes `vecLight * fExtrude` once before the edge loop
  (the three `fmul`s just after loc_7100ff) into scattered slots. `CVector vecExtrude = vecLight * fExtrude;` before
  the edge loop is 1661 bytes off against 1705, but it shares vecAC's slot and the frame stays 336 bytes.
