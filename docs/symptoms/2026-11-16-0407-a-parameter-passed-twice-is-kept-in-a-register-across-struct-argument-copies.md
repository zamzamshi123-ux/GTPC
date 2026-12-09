# A parameter passed twice is kept in a register across struct argument copies

Family: calls

**Symptom:** Arms that end in the same call don't cross-jump into the original's shared tail. The original reloads an
int argument from its parameter slot for each push (`mov ecx, [esp+88h]; push ecx` ... `mov ecx, [esp+8Ch]; push
ecx`) and copies the by-value struct arguments through ecx/edx and esi. Ours loads the value once into edx before the
copies, pushes it twice, and copies through edi and esi. The copies then differ from the other arms', so `merge sunk`
takes only `call; add esp`. In `CWaterLevel::SplitWaterTriangleAlongYLine` (6ee5a0), both `X1 == X3` arms end with
`RenderWaterTriangle(X1, ..., X1, Y3, P3)`, X1 being the first and seventh arguments. Ours has 7 calls against the
original's 5 (`jmp 6ef626`).

**Try:** pass an equal value under another name for one of the two uses (`X3` for the seventh argument, equal to X1
in that arm). cl then rereads each from its slot, the copies take the original's registers and the tails merge. 6ee5a0
matched with that in both arms plus `if (Y1 < Y3)` for Android's `Y3 > Y1` (FAKEMATCH #2769); X3 alone went from 3790
to 3715 bytes, and with the test as well it matched. libGTASA can't settle it: clang's GVN may replace X3 by X1 after
`cmp r8, r2; bne`.
