# What only a named local gives: an earlier call, a stored argument, a signed test, one store

Superseded by docs/symptoms/2026-11-14-0434-a-local-the-asm-needs-can-be-the-dwarfs-under-another-name-or-place.md: its "take the local as the original's" doesn't hold, as without a DWARF local the asm alone isn't evidence for one (decompiling.md#the-originals-debug-info).

Family: locals

**Symptom:** a FAKEMATCH local that Android's text doesn't have, where the asm shows one of these, and every in-place form
was tried:
- a call in an early argument made before the later arguments are read or pushed (`TheText.Get` before
  `InsertNumberInString`'s numbers, `C_PcSave::PopulateSlotInfo` 619140, `CGarages::PrintMessages` 447790), or an inline's
  first argument computed before its second (`-at.y` before `-at.x` into ATan2's `fpatan`, `CPedIK::PointGunInDirection`
  5fdc00, `PitchForSlope` 5fe0e0). cl evaluates arguments right to left (as with a constructor's, #2090), so in one
  statement the first argument comes last: 15, 163, 157 and 211 bytes off in Android's form;
- a float call result stored to a frame slot and pushed from there with `mov`/`push` (`fstp [esp+3c]; mov ecx, [esp+3c];
  push ecx`), where a nested call's result is `fstp`ed straight into the argument slot (`CGeneral::LimitRadianAngle` of
  the interior angle in the three `CTaskInterior*::ProcessPed`, 676d30/6772e0/677920: 238/29/30 bytes nested);
- a `UInt16` element read once with `movzx` and tested signed (`test edx, edx; jle`) before the same register is added:
  on the element itself, even as `(int)elem <= 0`, cl folds the test to `test dx, dx; jbe` and reads it again
  (`CAEAudioHardware::AllocateChannels` 5b9340, 45 bytes);
- a clamp kept on the x87 stack through the select and stored once before a call (`fcom 0; je; fstp st(0); fld 0; fstp
  stat; push; call`): measured in a scratch unit, `g[21] = Max(g[21], 0.0f); P(21);` stores in each arm (`mov stat, 0`),
  `float t = Max(g[21], 0.0f); g[21] = t; P(21);` stores once (`CStats::DecrementStat` 559fa0 inlined into 55b900/55c470).

**Try:** take the local as the original's and drop the FAKEMATCH tag, saying which of these the asm shows (#568, #729,
#744, #779's pText, #836, #1191). Keep only the locals the shape needs: for the interior angle, the angle local alone
matches and the heading can be nested as Android has it. A scratch unit compiles with plain `try-func.py <file>`
(no address): the object lands in `build/src/<path_with_underscores>.obj`, and `objdump -d -M intel` reads it, which is
a way round the logging compiler when it hangs in Wine.

Two more of the stored-and-pushed shape, a member rather than a call result: `CPed::TurnBody` (5e4000) stores
m_fLookHeading in a frame slot and pushes it for LimitRadianAngle (`mov ecx, [esi+73Ch]; mov edx, ecx; push edx;
mov [esp+0Ch], ecx`), and `CTrailer::PreRender` (6cfac0) stores PropRotate and then a slot it pushes from (`fst [member];
fstp [esp+0Ch]; mov ecx, [esp+0Ch]; push ecx`). Android passes the members straight in (0xc and 13 bytes off); a local
holding the value matches both (#994, #703; a fresh `float fAngle = PropRotate;` does now too).
