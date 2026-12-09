# A bracket in a header inline's return adds a scheduler node at every inlined call

Family: order

**Symptom:** a long straight block, scheduled in cl 13's 82-node regions, has the original's instructions and slots.
From one region cut onward, the integer instructions are woven into the x87 ones a few places off. Single brackets or
`* 1.0f` probes near the cut fix that cut and break a later one. `CClouds::RenderSkyPolys` (714650): 170 lines off. The
first poly's cut was 6 nodes early, and asm3's per-argument probes stopped at +537. Brackets round the CVector
expressions (`(Right * 1.4f)`, `((...))`, `(Center)`) add no node: they wrap class-typed values. `* 1.0f` on a scalar line
adds none either, as it's folded.

**Try:** count the inlined calls ahead of the first cut whose result is a float, and bracket the inline's body. Each
call site then carries one more `#615` node, so every cut moves by the same amount. In 714650 the grey colour lines
make six `CMaths::MultNorm` calls, all in the block's first region. Bracketing all six calls, `(CMaths::MultNorm(...)) +
(CMaths::MultNorm(...))`, matched the whole function: 3680 bytes, every region of the block. Five of the six did not.
Writing the header's `{ return (a * b); }` once does the same, and the other `MultNorm` callers (lights.cpp,
Renderer.cpp, PointLights.cpp) and its out-of-line copy still match. Neither form is backed: libGTASA's rows on
clouds.cpp 926-928 keep Android's spacing (`- I)) +`, `+ CMaths::MultNorm(`), and the inline's row (Maths.h:259 col 10)
doesn't settle the header's text. So the header bracket is tagged (FAKEMATCH #2818), as the smaller of the two. Run the
`* 1.0f` sweep first to learn the count a cut needs, then look for inlines whose sites give that count.
