# Two switch cases with the same body test each value

Folded into docs/decompiling.md#tests-and-branches on 2026-11-15.

Family: flow

**Symptom:** a switch on a result with two cases doing the same thing is tested value by value in the original (`movsx
eax, ax; dec eax; je; dec eax; jne`), where `case 1: case 2:` sharing one body gives a range test (`test eax, eax; jle;
cmp eax, 2; jg`) and makes the function bigger. Seen six times in `CAEPedAudioEntity::HandleFootstepEvent` (`4e13a0`,
#124), for `AreSoundsPlayingInBankSlot`'s `AE_SOUND_VIRTUALLY_PLAYING` and `AE_SOUND_PHYSICALLY_PLAYING`.

**Try:** give each case its own copy of the body and `break`: cl tests each value and then merges the two copies. That
left only the order of `push 0x1e` and `mov ecx, offset AESoundManager` inside the merged block (the original pushes both
arguments first), which `if`s, a `default`, a case for 0, `0` for `false` and the cases the other way round didn't fix:
the function is a draft.
