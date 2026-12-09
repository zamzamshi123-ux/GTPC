# 2026-11-17: CAEBankLoader::readAudioStreams (4dfe30) matches with the size written in each arm

**Done:** 4dfe30 matches and is accepted. Case 2's else arm now stores the sound's size into `pRequest->NumBytes` in each
arm of the last-sound test (`pRequest->NumBytes = <next offset> - pSound->BankOffset;`, pSound set first in both), and
reads the member back for NumSectors (`(pRequest->NumBytes >> 11) + 2`). The NextOffset and Size locals are gone. Found by
a generated sweep (helpers/s2/v4df_gen3.py in the coordinator's cache, 28 forms; the earlier 248 forms of v4df_gen.py and 56 of
v4df_gen2.py, with one shared sub after the test, all stayed at 15 or worse). PC-only, so there's no Android text or
libGTASA row for it; nothing in the form is unusual, so it isn't tagged.

**Learned:** the original's join block starts with `sub ecx, [eax]; mov [ebx-12h], ecx`, the two arms' identical tails
merged by cross-jumping (symptom 2026-11-13-1204's lever: registers are given out before cross-jumping, so each copy
counts). With one subtraction after the test, the next offset's range had three references in the join and always out-ranked
pSound (wl14b: 216 against 104-160), taking eax on the all-zero tie. With a subtraction and store per arm, the next offset
is a short temporary inside each arm, pSound is coloured first and takes eax, and the store ahead of the Offset update gives
the BankOffset reload the original has. NumSectors read from the member is the stored value forwarded, which is the
original's `mov esi, ecx` copy here. A join that starts with an instruction combining two values set in both arms, where a
priority tie can't be won from one statement, is worth writing in each arm.

**Next:** the same sweep's levers on 4c8e60, 6e1a60 and 5dad00 changed nothing (notes in each draft). 4c8e60's second-loop
zero and 6e1a60's dotProd range are still register-allocator requirements; 5dad00 still needs three unmerged induction
pointers.
