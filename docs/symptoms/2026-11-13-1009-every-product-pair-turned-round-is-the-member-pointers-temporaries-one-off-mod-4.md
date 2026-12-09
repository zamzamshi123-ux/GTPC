# Every product pair of an unrolled loop turned round: the member pointers' temporaries are one off mod 4

Folded into docs/decompiling.md#operand-order on 2026-11-14.

Family: floats

**Symptom:** a function is the original's length and its only differences are `fld a; fmul [esi + m]; fld b; fmul [esi
+ n]` pairs loaded the other way round, all of them (or all but one). `CBrightLights::Render` (7241c0): the six
unrolled vertices of `Coors.c + TrafficLightsUp[v] * Up.c + TrafficLightsSide[v] * Side.c`. With Android's source one
pair differed (vertex 2's y, 2 bytes); with `Size` made the static the original reads (which is right, see
2026-11-13-1009-a-literal-where-the-original-reads-a-writable-float) nearly all eighteen did, 67 bytes.

**Try:** read the `commute` lines for the statement. Each term is `(mul table+N$n [tvP+0])`, its hash the table
element's (32n) plus twice the pointer's, and a pointer that's one of C2's temporaries hashes by its number mod 4:
4000h times that, so an odd one adds 8000h and turns the pair round. Here the pointers were tv1894, tv2131, tv2146,
tv2141, tv2156 and tv2161 against tv1901, tv2138... before the static: seven lower, so one off mod 4 (and the table
elements' numbers, which had put the pool edge inside vertex 2, were now right: one more global ahead of them moved
the edge between vertices 1 and 2, where the original's pattern changes). One more temporary anywhere ahead puts all
six back: `(Size * 1.0f)` as a probe, or a named `float Angle = Vertex * (PI / 4.0f);` for the sine and cosine's
argument, which is what the match has (FAKEMATCH #2206, as Android repeats the expression). So a correct fix that makes
everything else worse can be one temporary from the match: count mod 4 before backing it out.
