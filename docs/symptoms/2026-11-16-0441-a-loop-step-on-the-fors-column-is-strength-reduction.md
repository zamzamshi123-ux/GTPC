# A loop step on the `for`'s own column is strength reduction, not a source form

Family: loops

**Symptom:** `lines.py --cols` shows one of several identical loops with its counter's `add` (and a down-counter's
`sub`) on the `for` keyword's column, where its siblings have them at their `++` and `<` columns, so the counter-name
rule (#2765: an `x++` at column c after t tabs is a name of c-t-1 characters) seems to say that loop was written
differently. 42de80 PickNextNodeRandomly's first loop (5114:2 against 5151:41/23 and 5186:41/23).

**Try:** first read the loop's own instructions. If its counter starts at 1, the body uses it minus 1 (42de80: the
inlined FindSequenceElement adds r11 + offset - 1) and the steps sit in a block only the back edge reaches, the ARM
loop-strength reduction replaced the counter with a counter + 1 copy and its own `Loop++` row went with it; the new
steps take the latch's location, which is the `for`. In 42de80 that loop is the only one with calls in its body. The
siblings' columns still back `for (Loop = 0; Loop < Neighbours; Loop++)` for all three, so nothing in the text changes
(x42, 2026-11-16).
