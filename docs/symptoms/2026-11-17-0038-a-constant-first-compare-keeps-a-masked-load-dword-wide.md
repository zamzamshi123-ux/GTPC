# A constant-first compare keeps a masked load dword-wide, tested as a byte

Family: flow

**Symptom:** a flag test on a struct member loaded from memory is `mov eax, dword [mem]; and eax, 1; test al, al` (a
dword load and `and`, then a BYTE test of the same register) in the original, where ours is `mov al, byte [mem];
test al, 1`. Every scratch register after it is then one turn off (ecx, edx, eax there for eax, ecx, edx here), so the
diff is much larger than the test itself. Seen in `Resolutions` (745920), with `if ((vm.flags & rwVIDEOMODEEXCLUSIVE) && ...)`.
Locals, casts to RwUInt8/bool/RwBool, inlines, `volatile`, `!= 0`, `== 1` and `> 0` all narrow the same way.

**Try:** put the constant on the left: `if (0 != (vm.flags & rwVIDEOMODEEXCLUSIVE) && ...)`. cl 13 kept the dword load
and `and ecx, 1` with `test cl, cl; je`, and 745920 matched (222 bytes to 0). `FALSE != x`, `0u != x` and `!(0 == x)`
gave the same code; `0 < x` and `0u < x` too but with `jle`/`jbe` (1 byte off); `x > 0`, `(RwInt32)x > (RwInt32)0` and
`x != (RwInt32)0` stayed narrowed. Unary minus (`-x`, `0 - x`, `x * -1`) also kept the dword `and` but left `neg ecx` for
the test. It was tagged FAKEMATCH (#2978), as the function is PC only and nothing backs the order there, though
Android's task code is written constant-first (`0 == m_pPartnerPed`, `NULL == m_pTargetVehicle`).
