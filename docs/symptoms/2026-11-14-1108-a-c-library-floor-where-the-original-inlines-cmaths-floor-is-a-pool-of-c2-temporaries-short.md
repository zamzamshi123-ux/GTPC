# A C library floor where the original inlines CMaths::Floor is a pool of C2 temporaries short

Folded into docs/decompiling.md#operand-order on 2026-11-15.

Family: floats

**Symptom:** a draft is off only by the order of a sum's terms (or a product's factors) in one place, the commute log
ranks them by C2 temporaries (`tvN`), and counting probes (`int zzN = 0;` lines, `* 1.0f` brackets) match only in a
band of about 32: too few or too many and it's off again. Nothing near the sum explains it.

**Seen:** `CCover::Update` (6997e0) summed the vehicle loop's Magnitude squares y, z, x where the original sums x, y,
z (6 bytes, 13 masked). Earlier passes measured it as C2's temporary numbering: the listing's `tv`s start at 819 with
0 to 25 probes (wrong order), 851 with 26 to 57 (right), 883 above; four or five `* 1.0f` pairs ahead of the loop
match too. The sector scan at the END of the function clamped `(Int32)floor(MinX / 50.0f + 60.0f)`, the C library's
`floor(float)`. The original's DWARF lists `CMaths::Floor` inlined at all four of those lines (206-209). Written
`(Int32)CMaths::Floor(...)`, with Maths.h's `static float Floor(float f) { return floorf(f); }`, the function matches
with nothing else changed. Floor's return is unbracketed, so by symptom 2026-11-14-0716 each call opens a pool of 32
for every later temporary, and the loop's strength-reduced temporaries are numbered after all the straight-line ones,
so a call after the loop moves them as much as one before it. The x87 code of the four floors is the same either way.

**Try:** when a draft needs a pool of temporaries (a band of 26-57 probes, or `tv` numbers 32 apart), run
`../gtasa-android/tools/locals.py` on the function and look for `CMaths::` inlines (Floor, Sqrt, Abs, Min, Max, ...)
where the draft calls the C library (`floor`, `sqrtf`, `fabs`) or a macro. For a loop's temporaries the call can be
anywhere in the function. In game code drafts on 2026-11-14 no other NONMATCHING block calls `floor`, `sqrtf`, `fabs`
and the like directly; matched functions that do weren't checked.
