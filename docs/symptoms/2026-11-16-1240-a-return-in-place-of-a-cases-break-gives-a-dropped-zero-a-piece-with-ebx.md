# A `return;` in place of one case's `break;` lets a dropped zero keep ebx outside the cases that hold constants

Family: flow

**Symptom:** a big void switch with a destructor object (an EH frame) keeps 0 in ebx for the whole function in the
original (`xor ebx, ebx` in the prologue, `push ebx` for each 0 argument, `cmp word ptr [esi + k], bx`), except in a few
cases where ebx holds the case's own constant (`mov ebx, 10h`) and that case pushes its zeros as immediates. Ours zeroes
eax in the prologue and pushes immediates everywhere: the zero is dropped (4dd4a0 `CAEFrontendAudioEntity::AddAudioEvent`,
0xc2 bytes longer). The colour log has the zero (`tv0`, weight 5, prio -52) dropped when one case's constant (weight 1,
prio 18, `free: ebx` only, as it has byte reads) takes ebx, and its later pieces dropped the same way by the other
cases' constants.

**Try:** `return;` in place of the `break;` that ends one of those cases, one site at a time (a cheap sweep, about 4 s
per try-func; the cases that hold constants come first). In 4dd4a0, only the LOADING_TUNE_START case (the 32h one, the
last case but one) does it. With `break;` the block list before colouring ("order regs") has a new join block at that
`break`'s line, laid out after the last case. With `return;` the case's own block stays before the last case, and the
function gets a separate return block at its closing brace. After the three constants take ebx, a weight-5 piece of the
zero (prio -34), cut away from their cases, takes ebx: the original's code byte for byte. `return;` in every case (231
lines off), in every case but the three (233), in the other two constant cases alone (unchanged), or a `goto end;` for
every `break` (unchanged) don't. Android has `break;`, so the return is tagged (FAKEMATCH #2830). VC10 compiles both
texts to the same code, so Steam doesn't choose.
