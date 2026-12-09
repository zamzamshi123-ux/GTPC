# VC6: one call after two arms that set its argument is copied into both arms, coloured as one range

Family: flow

**Symptom:** each arm of an if/else ends in its own call with a computed argument, and the exe's code differs from
ours in small temporaries around the pushes. In one arm the exe loads the reloaded stack argument into eax where we
use edx. In the other it moves the shifted result into ecx before the push (`shl edx, cl; mov ecx, edx; push ecx`)
where we push edx.

**Try:** compute the argument into one variable in both arms and make the call once after the if/else:
`if (c) size = a * b; else size = (a2 * b2) << s; RwStreamSkip(stream, size);`. The colour log has one `size`
range (ecx: the first arm's product register and the second arm's shift count), and the output has the call and its
tail in both arms, as the exe does, with the second arm's `mov ecx, edx` and the first arm's reload in eax. In 81f360 this fixed the skip
path's last two hunks. It also changed the colouring outside (rasExt took ebp, 26 off), which #3012's label form on
the arm's `levelHeight == 0` test put right.
