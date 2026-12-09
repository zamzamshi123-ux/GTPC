# A count kept apart from the index, with walking pointers, is a 16-bit loop index

Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-14.

Family: loops

**Symptom:** a loop over a few small arrays where the original has a pointer per array stepped by the element size
(`add esi, 44h`, `add ebx, 2`), the index in a register as well (`inc edi`, used for a byte array and stored for an
`fimul`), and a count that runs down from the bound in a stack slot (`mov dword ptr [esp + 18h], 4` ... `dec eax; mov
[esp + 1Ch], eax; jne`), with a register pushed just before the loop and popped after it. The draft indexes the arrays
with the index scaled (`mov word ptr [edi*2 + CounterFlashTimer], bp`), ends on `cmp edi, 4; jl`, keeps the constant 1
in ebp for the whole function and has a frame 4 bytes smaller. `CHud::DrawMissionTimers` (58b180), the counters' loop:
137 lines of diff, written `for (Int32 i = 0; i < 4; i++)`.

**Try:** make the index 16 bits: `for (UInt16 i = 0; i < 4; i++)`. cl can't scale a 16-bit index in an address, so it
strength-reduces each array reference to a pointer and counts the trips apart from the index, and the widened index it
still needs sits beside them; with four registers busy in the loop the count goes to the stack and the constant loses
its register. That one word took the function to 67 lines, all of them elsewhere. The same function's first loop was
already `UInt16` and shows the pattern in small (`add eax, 44h; inc ecx; dec edx; jne`). `Int16` and `UInt8` give the
same code here. Two more things finished it:

- the order of the pointers' increments at the loop's end (`add esi, 44h` before `add ebx, 2`) came with a reference
  to the element, `COnscreenCounterEntry &entry = CUserDisplay::OnscnTimer.CounterEntry[i];`, in place of the indexed
  expression written out at each use;
- `CFont::PrintString(x, y, TheText.Get(key))` works part of `x` out before the call to `Get` (the screen width
  converted and scaled, kept in two stack slots across the call), where the original calls `Get` first and then
  computes `x` on the x87 stack. The text in a local first, `char *pString = TheText.Get(key);`, gives that, as
  Android's `DrawScriptText` has it.
