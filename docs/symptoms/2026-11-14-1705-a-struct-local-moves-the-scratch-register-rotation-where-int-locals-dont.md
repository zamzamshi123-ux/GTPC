# A struct local moves the scratch-register rotation where int locals don't

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** a `switch` matches up to one case, and from there every case's spill reloads and short temporaries
(`mov reg, [arg]; push reg`, `movsx reg, ax`) take the register one step round eax/ecx/edx from the original's, to the
end of the function, with the code otherwise the same. In `MainWndProc` (747eb0) it started in WM_SIZING, where
`window` was reloaded into eax ahead of `push 2` instead of into ecx after the height's push, and the later cases
(SetCapture's argument, WM_MOUSEMOVE's x and y, the unit mask's `shl`/`test`, the last DefWindowProcA's arguments)
followed it: 150 bytes. Plain `int height`/`width` locals in either order, the call written inline and four locals for
the members all gave the same 150.

**Try:** an aggregate local for the values, assigned in the order the asm loads them: `RwRect r; r.h = rect->bottom -
rect->top; r.w = rect->right - rect->left;` and the call taking `r.w, r.h` gave the original's registers in that case
and in every case after it (150 -> 2 bytes). A RECT, a SIZE or an `int[2]` give the same, width first is 15 bytes off,
so the bytes say it was an aggregate but not which. The rotation itself shows in a scratch switch: moving a case that
loads two arguments ahead of the others turns the next case's `movsx ecx, ax` / `movsx edx, ax` into `movsx edx, ax` /
`movsx eax, ax` (docs/symptoms/2026-11-07-1804, 2026-11-11-1613).
