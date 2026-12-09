# A `?:` in a macro's argument is worked out in each copy of an unrolled loop

Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-14.

Family: loops

**Symptom:** a short loop over vertices that cl unrolls whole has the original's stores, but works a packed colour out
once per copy (`mov edx, eax / shl edx, 18h / or edx, ecx` twice and `shl eax, 18h / or eax, ecx`) where the original
does once (`movzx eax, bl / shl eax, 18h / or eax, ecx`) and stores eax three times. The function is a few bytes
longer than the original and everything after the first copy is scheduled differently, which reads as a scheduling
difference and isn't. `CVehicle::DoHeadLightBeam` (6e0e20): 319 bytes off, 9 bytes longer, with Android's
`RwIm3DVertexSetRGBA(&v[i], 255, 255, 255, (i == 2 || i == 3) ? 0 : col)`.

**Try:** count the shifts on each side before reading the order of anything. cl unrolls after it has looked for common
subexpressions, and with the `?:` inside the macro's argument each copy keeps a product of its own. With the select in
a local ahead of the macro (`uint8 alpha = col; if (i == 2 || i == 3) alpha = 0;`) the three copies share one, and
the function matches (a FAKEMATCH, #2165, as Android has no local). The five vertices written out with no loop match
too. Not matching: the positions in a loop and the colours written out (300 bytes), all positions and then all
colours (300), the colours first (290).
