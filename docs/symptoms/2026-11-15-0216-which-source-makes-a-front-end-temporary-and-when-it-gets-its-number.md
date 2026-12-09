# Which source makes a front-end temporary ($T), and when it gets its number

Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.

Family: locals

**Symptom:** a draft is one locals-class (c1) number off at some site (#2513's pools, #2532, #2553), and you want to know
whether a `$T` in the listing, a reference argument or a returned `CVector` is what makes the difference.

**What cl 13's front end does** (C1XX.DLL read in IDA, names in `/home/owner/.cache/gtasa-pc/ida/c1/NOTES.md`, and
checked on tiny cases with a hook that prints every temporary it makes):

- It makes a temporary in five places only: for a call that returns a class by value; for an explicit `T(a, b, c)`;
  for a one-argument `T(x)` conversion; when it binds a reference to something that isn't an lvalue of the reference's
  type (an implicit class conversion, an `int` or a float expression passed as `const float &`, a scalar `?:` passed
  by `const &`); and for the result of a `?:` of class type, on top of its arms' own.
- A class result that initialises a variable (`CVector v = f();`, `CVector v = a - b;`) or is returned
  (`return f();`, `return CVector(x, y, z);`) is built in place: the temporary is made and then dropped, and the back
  end never sees it. Every other use keeps it, including assigning it (`v = f();` goes through `operator=`'s reference,
  #1290), a compound assignment (`v += a - b;`), any reference parameter, operators included, and a reference local.
- Never a temporary: a class passed by value, an lvalue passed by reference, a call that returns a reference, a scalar
  `?:`, a scalar compound assignment, a scalar cast, or a `this` adjustment to a second base. A default argument of
  class type is built once at the declaration, but each call gets its own temporary, exactly as if it were written out.
- Temporaries are never shared: two in one expression, two statements or two sibling blocks are two symbols.

**When C2 numbers them:** while it reads the function's intermediate language, before any inlining, C2 gives a c1
number to each parameter, named local and temporary at its first reference, in source order (an unused named local gets
none, and a local first used late is numbered late, not at the top). These numbers are never freed. So they move every
inliner site by the same amount: a temporary, a reference local or an extra named local can't be the reason one site
is a number off and another isn't. That comes from the inliner (2026-11-15-0217).

**Try:** before writing a temporary in or out to fix one site, count with the rule above whether it changes the
function's total at all. To move one site only, look at the inline calls between that site and the previous one.
