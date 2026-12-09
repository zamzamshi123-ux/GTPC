# A branch that won't take Android's form can be waiting on a mismatch further down

Folded into docs/decompiling.md#closing-a-near-miss on 2026-11-14.

Family: flow

**Symptom:** the original has a call in each arm of an inline's ternary (`je`; `add esi, 30h`; `push esi`; `lea ecx`;
`call`; `jmp`; then `lea esi, [edi + 4]`; `push esi`; `lea ecx`; `call`), where Android's one statement,
`posCreate += pVehicle->GetPosition();`, compiles to `lea eax, [esi + 30h]`; `jne`; `lea eax, [edi + 4]` and one call,
and writing the call in each arm by hand hoists the `lea ecx` and adds in place (`add edi, 4`; `push edi`).
`CClouds::VolumetricCloudsRender` (716380) was a draft for that, 592 bytes off, with the loop after it using other
registers, which looked like a consequence.

**Try:** fix the rest of the function first, then go back to Android's statement. The loop further down had differences
of its own that the diff showed plainly once read past the first one: a local worked out ahead of the test that uses it
(`fstp` to its slot, then `fcomp` with the slot), a test the other way round (`test ecx, ecx`; `je` ahead of the float
compare, and `test ah, 41h`; `je` for a `>`: `if (alphaCloud == 0 || fCloudDistance > max) alphaCloud = 0; else {...}`
where Android has `if (fCloudDistance <= max && alphaCloud > 0) {...} else alphaCloud = 0;`), and a test Android has
and this build doesn't (`n > 0 &&`). With those the loop's variables take the original's registers, the ternary's
result is given `esi` (the allocator's log has it as `prefer: esi:1`, the register of the matrix pointer it's computed
from), `add esi, 30h` can't be folded into the `lea` / `jne` / `lea` form, and the layout pass copies the call into each
arm: Android's statement then matches as it is. So when a draft's note says a branch can't be reached by any form of its
own statement, look for what else differs, however far away: the allocator colours the whole function at once.
