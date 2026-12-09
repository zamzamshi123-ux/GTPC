# A redundant float bracket is one paren node, plus one on every later tv number, and four other forms give the same

Family: floats

**Symptom:** a matched function needs a bracket that libGTASA's columns rule out (round a product, a sum, a cast or a
whole right-hand side), and you want to know what the bracket really does before looking for the original's form.

**What a bracket does** (crL, black-box: logging cl 13 with the game's flags and the build's precompiled header, toy
units in `~/.cache/gtasa-pc/research/crL/t/`, `nm*.cpp`, `p1.cpp`):

- Round float arithmetic, a bracket is one `paren` IL node. It shows in three places and nowhere else: one more `#615`
  node in the block's scheduler region; `(paren ...)` in the `commute` lines, where it weighs one level more (an operand
  is ranked as a sub-tree, not as a leaf); and one more number for every C2 `tv` temporary numbered after it, anywhere
  in the function (`g1 = (k * g2) * g1;`: tv355 -> tv356 for a loop's pointer temporary written after it). Brackets
  round a leaf, an integer or a pointer leave nothing.
- These forms give exactly the same (`#615` +1, tv +1), measured side by side:

  | Form | `#615` | tv |
  |---|---|---|
  | `g1 = k * g2 * g1;` (plain) | 0 | +0 |
  | `g1 = (k * g2) * g1;` | 1 | +1 |
  | `float t = k * g2; g1 = t * g1;`, or `float t; t = k * g2;` (used once) | 1 | +1 |
  | `g1 = IdR(k * g2) * g1;`, an inline taking `const float &` | 1 | +1 |
  | `g1 = MUL(k, g2) * g1;`, a macro's own brackets | 1 | +1 |
  | `g1 = (float)(k * g2) * g1;`, a cast of float arithmetic | 1 | +1 |
  | `g1 = Id(k * g2) * g1;`, an inline taking `float` by value | 0 | +0 |
  | `float t = k * g2; g1 = t * g1 + t;` (used twice) | 1 | +2 |
  | `(float)((double)k * g2)` | 1 | +4 |

- For an int-to-float conversion (`Use(x / 255.0f)` with `Int16 x`), the conversion takes a `paren` only from a bracket
  (`((float)x) / 255.0f`), a named float (`float a = x;`), a `const float &` inline or a macro's brackets. `(float)x`,
  `float(x)`, `static_cast<float>(x)`, `(float)(int)x`, `(float)(float)x`, `(float)(double)x`, a by-value inline (`Id(x)`,
  `inline float Cvt(Int16)`), `x * kInv`, `x / (float)255`, `/ 255.0` and `+ 0.0f` all give none.
- Dead code numbers nothing: an unused float (initialised or not, with a dead load or a dead product), an unused
  `CVector` with its inline constructor, a static, `(void)expr`, an unused pointer or a bare block leave every tv
  number as it was (crF's F4 holds for tv numbers too). Live code does: a store `g1 = k * g2;` is +1.
- Locals' own C2 symbol numbers (`_i$13570$5`, the commute hash `(number mod 8) * 2000h` of a local) count only the
  locals before them that have a store: `float u;` 0, `float u = 1.0f;` or `float u; u = 1.0f;` 1 (two stores still 1),
  `const float &u = k;` 1, a `CVector` with an inline constructor 2, a static 0, any local declared after 0.

**Try:** to replace a tagged bracket, the natural form has to come from the list above and be backed: a local the
DWARF declares with a location and that our text writes inline (one use: it is the bracket), a macro the file has, or an
inline with a `const &` parameter that libGTASA's DWARF shows. Anything else changes the count by another amount: look
for the needed `#615`/tv delta with `cmp.py` (crL's kit: `bin/lcg.sh` logging compile of a copy, `bin/fn.py` one
function's lines, `bin/cmp.py` the delta between two compiles) and then for a backed form with that delta. A dead
declaration can pay a local-number difference but never a tv one.
